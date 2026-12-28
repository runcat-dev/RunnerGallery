const COMMENT_MARKER = "<!-- runner-validation -->";
const COMMENT_AUTHOR = "github-actions[bot]";
const VALIDATION_JOB_NAME = "Validate runner assets";
const VALIDATION_TITLE_RE = /^(Runner: |Runner validation$)/;
const INTERNAL_ERROR_PREFIX = "Internal error while validating this runner:";
const MAX_MESSAGE_LENGTH = 1000;
const ZERO_WIDTH_SPACE = "\u200b";
const GUIDE_URL = "https://github.com/runcat-dev/RunnerGallery/blob/main/CONTRIBUTING.md";

// Error messages quote file names and JSON values chosen by the contributor, so
// they must not be able to mention people, add links, or inject markup.
function escapeMarkdown(text) {
  const singleLine = text.replace(/\s+/g, " ").trim().slice(0, MAX_MESSAGE_LENGTH);
  return singleLine
    .split(/(`[^`]+`|(?:https?:\/\/|www\.)[^\s`)]+)/i)
    .map((part, index) => {
      const isCodeOrUrl = index % 2 === 1;
      if (isCodeOrUrl) return part.startsWith("`") ? part : `\`${part}\``;
      return part
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/[\\`*_[\]~|!>]/g, "\\$&")
        .replace(/[@#]/g, `$&${ZERO_WIDTH_SPACE}`);
    })
    .join("");
}

function failureBody(problems, runUrl) {
  const listed = problems.map(({ path, message }) => `- ${escapeMarkdown(`\`${path.replace(/`/g, "")}\``)}: ${escapeMarkdown(message)}`);
  return [
    COMMENT_MARKER,
    "### ❌ Some checks failed",
    "",
    "Thank you for your contribution! Please fix the following, then push to the same branch. There is no need to open a new Pull Request.",
    "",
    ...listed,
    "",
    "The checks run again after every push, and this comment is updated with the latest result. If this is your first contribution, each run has to be approved by the maintainer first, so it may take a while.",
    "",
    `See [CONTRIBUTING.md](${GUIDE_URL}) for the requirements, and the [full result](${runUrl}) in case there are more problems than listed here.`,
  ].join("\n");
}

function successBody() {
  return [
    COMMENT_MARKER,
    "### ✅ All checks passed",
    "",
    "The problems reported here earlier have been fixed. Thank you! The maintainer will review your Pull Request.",
  ].join("\n");
}

async function findPullRequest(github, repository, run) {
  if (!run.head_repository) return undefined;
  const { data: pullRequests } = await github.rest.pulls.list({
    ...repository,
    state: "open",
    head: `${run.head_repository.owner.login}:${run.head_branch}`,
  });
  return pullRequests.find((pullRequest) => pullRequest.head.sha === run.head_sha);
}

async function findProblems(github, repository, run) {
  const jobs = await github.paginate(github.rest.actions.listJobsForWorkflowRun, { ...repository, run_id: run.id });
  const job = jobs.find(({ name }) => name === VALIDATION_JOB_NAME);
  if (!job) return [];
  const annotations = await github.paginate(github.rest.checks.listAnnotations, { ...repository, check_run_id: job.id });
  return annotations.filter(
    ({ annotation_level: level, title, message }) =>
      level === "failure" && VALIDATION_TITLE_RE.test(title ?? "") && !message.startsWith(INTERNAL_ERROR_PREFIX),
  );
}

async function findComment(github, repository, pullRequest) {
  const comments = await github.paginate(github.rest.issues.listComments, {
    ...repository,
    issue_number: pullRequest.number,
    per_page: 100,
  });
  return comments.find(({ user, body }) => user?.login === COMMENT_AUTHOR && body?.startsWith(COMMENT_MARKER));
}

module.exports = async ({ github, context, core }) => {
  const run = context.payload.workflow_run;
  const repository = context.repo;

  if (!["success", "failure"].includes(run.conclusion)) {
    core.info(`Nothing to report for a run that ended as ${run.conclusion}.`);
    return;
  }

  const pullRequest = await findPullRequest(github, repository, run);
  if (!pullRequest) {
    core.info("No open pull request is at this commit; it was closed or has newer commits.");
    return;
  }

  const hasPassed = run.conclusion === "success";
  const problems = hasPassed ? [] : await findProblems(github, repository, run);
  if (!hasPassed && problems.length === 0) {
    core.info("The run failed without reporting any problem with the runner, such as when it was never approved.");
    return;
  }

  const comment = await findComment(github, repository, pullRequest);
  if (hasPassed && !comment) {
    core.info("The checks passed and there is no earlier failure to update.");
    return;
  }

  const body = hasPassed ? successBody() : failureBody(problems, run.html_url);
  if (comment) {
    await github.rest.issues.updateComment({ ...repository, comment_id: comment.id, body });
  } else {
    await github.rest.issues.createComment({ ...repository, issue_number: pullRequest.number, body });
  }
  core.info(`Reported the result on #${pullRequest.number}.`);
};

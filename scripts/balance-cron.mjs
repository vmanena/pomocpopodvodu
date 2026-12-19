// Cloudflare Cron Triggers: 43 4 * * * and 43 5 * * * (UTC).
const localTime = new Intl.DateTimeFormat("en-GB", {
  timeZone: "Europe/Prague", hour: "2-digit", minute: "2-digit", hourCycle: "h23",
});

export default {
  async scheduled(event, env) {
    // Exactly one of the two UTC triggers is 06:43 in Prague.
    if (localTime.format(new Date(event.scheduledTime)) !== "06:43") return;
    if (!env.GITHUB_DISPATCH_TOKEN) throw new Error("Missing GitHub dispatch secret");
    const result = await fetch(
      "https://api.github.com/repos/vmanena/pomocpopodvodu/actions/workflows/update-balance.yml/dispatches",
      {
        method: "POST",
        redirect: "manual",
        headers: {
          "Authorization": "Bearer " + env.GITHUB_DISPATCH_TOKEN,
          "Accept": "application/vnd.github+json",
          "Content-Type": "application/json",
          "User-Agent": "pomocpopodvodu-balance-cron",
          "X-GitHub-Api-Version": "2026-03-10",
        },
        body: JSON.stringify({ ref: "main", inputs: { force: false } }),
      },
    );
    if (!result.ok) throw new Error("GitHub dispatch failed: HTTP " + result.status);
    const run = result.status === 200 ? await result.json() : {};
    console.log("GitHub dispatch accepted", { runId: run.workflow_run_id ?? null });
  },
};

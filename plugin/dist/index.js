import { execFile } from "node:child_process";
import { homedir } from "node:os";
import { join } from "node:path";
import { defineToolPlugin } from "openclaw/plugin-sdk/tool-plugin";
import { Type } from "typebox";
// Thin on purpose: every decision is made by sexton.py, which runs on the host and trusts nothing the agent says.
const sexton = (args, script, signal) => new Promise((resolve, reject) => execFile("python3", [script, ...args], { timeout: 1_200_000, maxBuffer: 32e6, signal }, (err, out, errText) => out.trim() ? resolve(out.trim()) : reject(new Error(errText.slice(-600) || String(err)))));
const day = (what) => Type.String({ pattern: "^\\d{4}-\\d{2}-\\d{2}$", description: what });
const Config = Type.Object({ sexton: Type.Optional(Type.String({ description: "Path to sexton.py" })) });
const patient = Type.Optional(Type.Union([Type.Literal("shop"), Type.Literal("requests")], { description: "Which patient: shop (default) or requests" }));
const who = (p) => (p ? ["--patient", p] : []);
const path = (c) => c.sexton ?? join(homedir(), "ghost/host/sexton.py");
export default defineToolPlugin({
    id: "ghost-of-production",
    name: "The Ghost of Production Yet to Come",
    description: "Take a sealed copy of your software into the future and find the day it dies.",
    configSchema: Config,
    tools: (tool) => [
        tool({
            name: "ghost_visit",
            label: "Visit the future",
            description: "Run the original software on the given future dates, in order, in a brand-new OpenShell sandbox with no network. Returns whether it was alive on each date, what failed, its logs, and everything it tried to send. Optionally applies a repair directory from your workshop first.",
            parameters: Type.Object({
                patient,
                dates: Type.Array(day("Date to visit"), { minItems: 1, maxItems: 60 }),
                jobs: Type.Optional(Type.Boolean({ description: "Also run its scheduled jobs: invoices, reminders, emails. Default true." })),
                repair: Type.Optional(Type.String({ description: "Directory under /sandbox that contains repair.sh" })),
            }),
            execute: ({ patient: w, dates, jobs, repair }, config, ctx) => sexton(["visit", ...who(w), ...(jobs === false ? [] : ["--jobs"]), ...(repair ? ["--repair", repair] : []), "--dates", ...dates], path(config), ctx.signal),
        }),
        tool({
            name: "ghost_bury",
            label: "Raise a gravestone",
            description: "Claim a death. The sexton rebuilds the software from its original image and confirms it is alive the day before and dead on the day, then engraves the stone. Refuses if you are wrong.",
            parameters: Type.Object({ patient, died: day("First dead day"), last_good: day("The day before"), cause: Type.String({ maxLength: 160, description: "Cause of death, in at most 12 plain words" }) }),
            execute: (p, config, ctx) => sexton(["bury", ...who(p.patient), "--died", p.died, "--last-good", p.last_good, "--cause", p.cause], path(config), ctx.signal),
        }),
        tool({
            name: "ghost_save",
            label: "Change the future",
            description: "Claim a repair. The sexton rebuilds the software, applies your repair with no network, and confirms it is alive today, on the day it used to die, halfway, and on the last date you claim, with every customer, invoice and test still there. Refuses if it doesn't hold.",
            parameters: Type.Object({ patient, repair: Type.String({ description: "Directory under /sandbox that contains repair.sh" }), died: day("The death this prevents"), until: day("Last date you have seen it alive"), next_death: Type.Optional(day("The next first dead day with the repair in place, the day after until. The sexton confirms this too")), summary: Type.String({ maxLength: 240, description: "What you changed, in one plain sentence" }) }),
            execute: (p, config, ctx) => sexton(["save", ...who(p.patient), "--repair", p.repair, "--died", p.died, "--until", p.until, "--summary", p.summary, ...(p.next_death ? ["--next-death", p.next_death] : [])], path(config), ctx.signal),
        }),
    ],
});

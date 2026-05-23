# Issues de CodeQL en opencode

Total issues: 218

## Top 10 issues de CodeQL (extracto)
- rule: js/request-forgery | nivel: warning | archivo: github/index.ts
  - línea: 465
  - mensaje: The [URL](1) of this request depends on a [user-provided value](2).
  - snippet:
    463: 
    464:     // Download image
    465:     const res = await fetch(url, {
    466:       headers: {
    467:         Authorization: `Bearer ${accessToken}`,

- rule: js/request-forgery | nivel: warning | archivo: packages/opencode/src/cli/cmd/github.ts
  - línea: 839
  - mensaje: The [URL](1) of this request depends on a [user-provided value](2).
  - snippet:
    837:           const tag = m[0]
    838:           const url = m[1]
    839:           const start = m.index
    840:           const filename = path.basename(url)
    841: 

- rule: js/double-escaping | nivel: warning | archivo: packages/ui/src/context/marked.tsx
  - línea: 440
  - mensaje: This replacement may produce '&' characters that are double-unescaped [here](1).
  - snippet:
    438:   for (const match of matches) {
    439:     const [fullMatch, lang, escapedCode] = match
    440:     const code = escapedCode
    441:       .replace(/&lt;/g, "<")
    442:       .replace(/&gt;/g, ">")

- rule: js/incomplete-sanitization | nivel: warning | archivo: packages/console/core/script/promote-models.ts
  - línea: 32
  - mensaje: This does not escape backslash characters in the input.
  - snippet:
    30: // update the secret
    31: const envFile = Bun.file(path.join(os.tmpdir(), `models-${Date.now()}.env`))
    32: await envFile.write(values.map((v, i) => `ZEN_MODELS${i + 1}="${v.replace(/"/g, '\\"')}"`).join("\n"))
    33: await $`bun sst secret load ${envFile.name} --stage ${stage}`.cwd(root)

- rule: js/incomplete-sanitization | nivel: warning | archivo: packages/console/core/script/pull-models.ts
  - línea: 32
  - mensaje: This does not escape backslash characters in the input.
  - snippet:
    30: // update the secret
    31: const envFile = Bun.file(path.join(os.tmpdir(), `models-${Date.now()}.env`))
    32: await envFile.write(values.map((v, i) => `ZEN_MODELS${i + 1}="${v.replace(/"/g, '\\"')}"`).join("\n"))
    33: await $`bun sst secret load ${envFile.name}`.cwd(root)

- rule: js/incomplete-sanitization | nivel: warning | archivo: packages/console/core/script/update-models.ts
  - línea: 42
  - mensaje: This does not escape backslash characters in the input.
  - snippet:
    40: 
    41: const envFile = Bun.file(path.join(os.tmpdir(), `models-${Date.now()}.env`))
    42: await envFile.write(newValues.map((v, i) => `ZEN_MODELS${i + 1}="${v.replace(/"/g, '\\"')}"`).join("\n"))
    43: await $`bun sst secret load ${envFile.name} --stage frank`.cwd(root)

- rule: js/incomplete-sanitization | nivel: warning | archivo: packages/desktop-electron/src/main/apps.ts
  - línea: 23
  - mensaje: This does not escape backslash characters in the input.
  - snippet: archivo no encontrado: /workspaces/produccion_software_emi305/data/repos/opencode/packages/desktop-electron/src/main/apps.ts

- rule: js/incomplete-sanitization | nivel: warning | archivo: packages/opencode/src/cli/cmd/run.ts
  - línea: 308
  - mensaje: This does not escape backslash characters in the input.
  - snippet:
    306:           if (!(await Filesystem.exists(resolvedPath))) {
    307:             UI.error(`File not found: ${filePath}`)
    308:             process.exit(1)
    309:           }
    310: 

- rule: js/command-line-injection | nivel: warning | archivo: packages/opencode/src/util/process.ts
  - línea: 62
  - mensaje: This command line depends on a [user-provided value](1).
This command line depends on a [user-provided value](1).
This command line depends on a [user-provided value](1).
This command line depends on a [user-provided value](1).
This command line depends on a [user-provided value](2).
This command line depends on a [user-provided value](3).
This command line depends on a [user-provided value](4).
This command line depends on a [user-provided value](5).
This command line depends on a [user-provided value](6).
  - snippet:
    60:   opts.abort?.throwIfAborted()
    61: 
    62:   const proc = launch(cmd[0], cmd.slice(1), {
    63:     cwd: opts.cwd,
    64:     shell: opts.shell,

- rule: js/command-line-injection | nivel: warning | archivo: packages/opencode/src/util/process.ts
  - línea: 62
  - mensaje: This command line depends on a [user-provided value](1).
This command line depends on a [user-provided value](2).
This command line depends on a [user-provided value](3).
This command line depends on a [user-provided value](4).
This command line depends on a [user-provided value](5).
  - snippet:
    60:   opts.abort?.throwIfAborted()
    61: 
    62:   const proc = launch(cmd[0], cmd.slice(1), {
    63:     cwd: opts.cwd,
    64:     shell: opts.shell,

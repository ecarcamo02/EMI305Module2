# Issues de CodeQL en claude-code-action

Total issues: 16

## Top 10 issues de CodeQL (extracto)
- rule: js/incomplete-multi-character-sanitization | nivel: warning | archivo: src/github/utils/sanitizer.ts
  - línea: 100
  - mensaje: This string may still contain [<!--](1), which may cause an HTML element injection vulnerability.
  - snippet:
    98: 
    99: export const stripHtmlComments = (content: string) =>
    100:   content.replace(/<!--[\s\S]*?-->/g, "");

- rule: js/xss-through-dom | nivel: warning | archivo: docs/create-app.html
  - línea: 690
  - mensaje: [DOM text](1) is reinterpreted as HTML without escaping meta-characters.
  - snippet:
    688:         }
    689:         const form = document.getElementById("org-form");
    690:         form.action = `https://github.com/organizations/${orgName}/settings/apps/new`;
    691:         form.submit();
    692:       }

- rule: js/http-to-file-access | nivel: warning | archivo: src/github/utils/image-downloader.ts
  - línea: 212
  - mensaje: Write to file system depends on [Untrusted data](1).
  - snippet:
    210:           const buffer = Buffer.from(arrayBuffer);
    211: 
    212:           await fs.writeFile(localPath, buffer);
    213:           console.log(`✓ Saved: ${localPath}`);
    214: 

- rule: js/file-access-to-http | nivel: warning | archivo: src/entrypoints/post-buffered-inline-comments.ts
  - línea: 66
  - mensaje: Outbound network request depends on [file data](1).
  - snippet:
    64:         "anthropic-version": "2023-06-01",
    65:       },
    66:       body: JSON.stringify({
    67:         model: "claude-haiku-4-5",
    68:         max_tokens: 1024,

- rule: js/file-access-to-http | nivel: warning | archivo: src/mcp/github-file-ops-server.ts
  - línea: 281
  - mensaje: Outbound network request depends on [file data](1).
  - snippet:
    279:                 "Content-Type": "application/json",
    280:               },
    281:               body: JSON.stringify({
    282:                 content: binaryContent.toString("base64"),
    283:                 encoding: "base64",

- rule: js/regex/missing-regexp-anchor | nivel: warning | archivo: src/github/api/config.ts
  - línea: 4
  - mensaje: When this is used as a regular expression on a URL, it may match anywhere, and arbitrary hosts may come before or after it.
  - snippet:
    2:   process.env.GITHUB_API_URL || "https://api.github.com";
    3: export const GITHUB_SERVER_URL =
    4:   process.env.GITHUB_SERVER_URL || "https://github.com";

- rule: js/insecure-temporary-file | nivel: warning | archivo: base-action/src/prepare-prompt.ts
  - línea: 69
  - mensaje: Insecure creation of file in [the os temp dir](1).
Insecure creation of file in [the os temp dir](2).
Insecure creation of file in [the os temp dir](3).
Insecure creation of file in [the os temp dir](4).
Insecure creation of file in [the os temp dir](5).
  - snippet:
    67:   const dirPath = promptPath.substring(0, promptPath.lastIndexOf("/"));
    68:   await mkdir(dirPath, { recursive: true });
    69:   await writeFile(promptPath, prompt);
    70: }
    71: 

- rule: js/insecure-temporary-file | nivel: warning | archivo: base-action/test/prepare-prompt.test.ts
  - línea: 44
  - mensaje: Insecure creation of file in [the os temp dir](1).
  - snippet:
    42:   test("should use existing file when promptFile is provided", async () => {
    43:     const testFilePath = "/tmp/test-prompt.txt";
    44:     await writeFile(testFilePath, "Prompt from file");
    45: 
    46:     const input: PreparePromptInput = {

- rule: js/insecure-temporary-file | nivel: warning | archivo: base-action/test/prepare-prompt.test.ts
  - línea: 83
  - mensaje: Insecure creation of file in [the os temp dir](1).
  - snippet:
    81:   test("should fail when prompt is empty", async () => {
    82:     const emptyFilePath = "/tmp/empty-prompt.txt";
    83:     await writeFile(emptyFilePath, "");
    84: 
    85:     const input: PreparePromptInput = {

- rule: js/insecure-temporary-file | nivel: warning | archivo: base-action/test/prepare-prompt.test.ts
  - línea: 101
  - mensaje: Insecure creation of file in [the os temp dir](1).
  - snippet:
    99:   test("should fail when both prompt and promptFile are provided", async () => {
    100:     const testFilePath = "/tmp/test-prompt.txt";
    101:     await writeFile(testFilePath, "Prompt from file");
    102: 
    103:     const input: PreparePromptInput = {

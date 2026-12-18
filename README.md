# AI Danger Monitor: auto-updating website

## Publish on GitHub Pages
1. Create a public GitHub repository, for example `ai-danger-monitor`.
2. Upload the **contents** of this package to the repository root, including the hidden `.github` folder. GitHub web upload supports dragging the extracted folders; alternatively use GitHub Desktop.
3. In **Settings > Pages**, choose **Deploy from a branch**, branch **main**, folder **/(root)**, and Save.
4. In **Actions > Update AI misuse news**, select **Run workflow** to populate the initial feed. Check that it completes successfully.
5. Visit `https://YOUR-USERNAME.github.io/ai-danger-monitor/` after Pages deploys.

The workflow refreshes at approximately **06:17 UTC daily** (GitHub scheduled runs can be delayed or skipped). Manual updates are available through **Run workflow**.

## Important distinctions
- Latest reports are aggregated Google News RSS search results, **not verified incident records**. Some may be duplicates, allegations, irrelevant or subsequently corrected.
- The colour gauge is a **fixed illustrative historical score**. It is deliberately **not** automatically increased by the number of headlines. There is no defensible risk index in this package.
- Google News RSS is an external service and can change or block requests. If feeds fail, the last successful data remains.
- If Actions cannot push, check repository Actions workflow permissions and branch protection settings.
- The browser reads `data/latest.json` on page load. Refresh the browser to see new data.
- GitHub Pages must be enabled; uploading files alone does not publish them.

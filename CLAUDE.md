# GitHub Preview Utility - Guide for Claude

## Overview

The `github-preview.html` file is a standalone HTML utility that allows you to preview HTML files hosted on GitHub repositories. It automatically converts GitHub blob URLs to raw URLs and renders the HTML content in an iframe with a clean, modern interface.

## When to Use This Utility

Use the GitHub preview utility when:

1. **Testing HTML files in GitHub repositories** - Preview HTML pages without cloning the entire repository
2. **Reviewing pull requests** - Quickly view HTML changes in PRs before merging
3. **Demonstrating web pages** - Share previews of HTML files with stakeholders
4. **Validating HTML output** - Check that generated HTML files render correctly
5. **Debugging web pages** - Test HTML files in isolation from their original environment

## How It Works

The utility converts GitHub blob URLs to raw URLs:

**Input:** `https://github.com/user/repo/blob/main/file.html`
**Converts to:** `https://raw.githubusercontent.com/user/repo/main/file.html`

It then fetches the raw HTML and renders it in a sandboxed iframe for safe viewing.

## Usage Methods

### Method 1: Interactive Mode

1. Open `github-preview.html` in a web browser (locally or hosted)
2. Paste a GitHub URL to an HTML file in the input field
3. Click "Load Preview" or press Enter
4. The HTML content will render below

**Example URLs:**
```
https://github.com/user/repo/blob/main/index.html
https://github.com/user/repo/blob/develop/docs/guide.html
https://github.com/user/repo/blob/feature-branch/examples/demo.html
```

### Method 2: Direct URL Parameter (Full-Screen Mode)

For automated workflows or direct sharing, append the GitHub URL as a query parameter:

```
github-preview.html?url=https://github.com/user/repo/blob/main/file.html
```

This mode:
- Automatically loads the preview on page load
- Displays in full-screen mode (hides the input interface)
- Perfect for sharing or embedding in workflows

## Integration with Claude Code Workflows

### Scenario 1: After Creating/Modifying HTML Files

When you create or modify HTML files in a repository:

```bash
# 1. Commit and push your HTML changes
git add index.html
git commit -m "Update landing page"
git push

# 2. Get the GitHub URL for the file
# Format: https://github.com/username/repo/blob/branch/path/to/file.html

# 3. Open github-preview.html in a browser and paste the URL
# OR construct a direct link:
# file:///path/to/github-preview.html?url=https://github.com/user/repo/blob/main/index.html
```

### Scenario 2: Reviewing HTML in Pull Requests

When reviewing PRs with HTML changes:

1. Navigate to the HTML file in the PR's "Files changed" tab
2. Click "View file" to get the blob URL
3. Use the preview utility to see how it renders
4. Compare with the base branch version

### Scenario 3: Hosting the Utility

For team-wide access, host `github-preview.html` on:
- GitHub Pages (this repo uses it!)
- Internal web server
- Cloud storage (S3, GCS) with public access

Then share the hosted URL with your team for consistent access.

## Important Notes

### Security
- The iframe uses `sandbox="allow-scripts allow-same-origin allow-forms"` for safe rendering
- Only use with trusted repositories
- The utility fetches raw content directly from GitHub

### Limitations
- Requires the HTML file to be in a public repository (or accessible with your GitHub session)
- Relative paths in HTML (images, CSS, JS) must be absolute GitHub raw URLs or hosted elsewhere
- CORS restrictions may apply for external resources

### Troubleshooting

**Error: "Not a GitHub URL"**
- Ensure the URL starts with `https://github.com`

**Error: "Invalid GitHub file URL format"**
- URL must follow format: `github.com/user/repo/blob/branch/path/file.html`
- Make sure `/blob/` is in the URL path

**Error: "Failed to fetch: 404"**
- File doesn't exist at that path/branch
- Repository might be private (utility works with public repos by default)

**Preview doesn't render correctly**
- Check if HTML has relative paths to resources
- Verify external resources are accessible (check browser console)

## Examples for Common Tasks

### Example 1: Preview Documentation Site
```
URL: https://github.com/myorg/docs/blob/main/dist/index.html
Use: github-preview.html?url=https://github.com/myorg/docs/blob/main/dist/index.html
```

### Example 2: Review Landing Page Changes
```
1. Open PR with landing page updates
2. Navigate to index.html in "Files changed"
3. Copy the blob URL
4. Paste into github-preview.html
5. Compare rendered output with requirements
```

### Example 3: Share Demo with Stakeholders
```
1. Commit demo.html to repository
2. Create shareable link:
   https://your-site.github.io/github-preview.html?url=https://github.com/you/project/blob/main/demo.html
3. Send link to stakeholders
```

## Best Practices

1. **Version Control**: Always commit HTML changes before previewing
2. **Branch Awareness**: Use the correct branch in the URL (main, develop, feature-branch)
3. **Resource Paths**: For complex HTML with dependencies, use absolute URLs for resources
4. **Testing**: Test in the preview utility before sharing with others
5. **Documentation**: Include preview links in PR descriptions for easy review

## Claude Code Automation Tips

When working with HTML files in repositories, Claude can:

1. **Auto-generate preview URLs** after committing HTML changes
2. **Include preview links** in git commit messages or PR descriptions
3. **Validate HTML** before suggesting preview
4. **Create shareable links** using the URL parameter method

Example workflow automation:
```bash
# After modifying HTML
git add index.html
git commit -m "Update homepage

Preview: github-preview.html?url=https://github.com/user/repo/blob/main/index.html"
git push
```

---

**Quick Reference:**
- File: `github-preview.html`
- Purpose: Preview GitHub-hosted HTML files
- Input: GitHub blob URLs
- Output: Rendered HTML in iframe
- Modes: Interactive or URL parameter (full-screen)

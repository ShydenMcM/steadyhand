# Releasing steadyhand

steadyhand releases the way every Shyden Labs project does:
[How a ticket reaches production](https://github.com/shyden-labs/repo-template/blob/main/docs/release-process.md)
in shyden-labs/repo-template, whose workflows this repository calls. This page holds only what is
different for a browser extension. Nothing has been released to the Chrome Web Store yet.

## Where a build goes

| Environment | What it is | How a build gets there |
| --- | --- | --- |
| DEV | The extension built from a pull request, attached to its run as `extension-dev` | Every pull request, by itself. `smoke-dev` then loads that file in Chromium, Chrome and Edge. |
| TEST | An unlisted Chrome Web Store item | Pushing a `vX.Y.Z` tag starts `release-extension.yml` |
| PROD | The public Chrome Web Store item, and the zip on the GitHub release | `promote-extension.yml`, started by hand on the tag, after Shyden's approval |

TEST and PROD take the same zip. It is built once from the tag, and its origin is attested.

## Cutting a release

1. **Set the version first.** The store refuses an upload whose manifest version is not the tag's, or
   is not higher than the last one uploaded. The manifest takes its version from
   `extension/package.json`, so a pull request sets it there (`npm version --no-git-tag-version X.Y.Z`
   in `extension/`) and merges before the tag.
2. **Shyden says when.** A session then pushes the tag `vX.Y.Z` as the project's App. Its run checks the
   commit, builds and attests the zip, publishes the pre-release with the zip attached and uploads it to
   the TEST item.
3. **The store reviews TEST's upload too.** An unlisted item goes through the same review as a public one,
   so "in review" is a healthy state there.
4. **The browser run and the sign-off.** The browser suite runs on every desktop browser the extension
   supports, and Shyden signs it off on the tag's commit.
5. **Promote, on the tag itself:** `gh workflow run promote-extension.yml --ref vX.Y.Z -f tag=vX.Y.Z`. The
   `prod` environment accepts release tags only, so a run started on a branch is refused. The gate wants
   every check green, the sign-off, 24 hours on TEST and no open `blocking` issue; then it waits for
   Shyden's approval.

## When a release goes wrong

- **A failed check on the live item rolls it back** through the store, which publishes the previous
  version again under a new, higher number: a rollback from 0.3.0 to 0.2.0 is live as 0.3.0.1. The next
  release's version must be higher than that.
- **The signing key is lost or leaked.** Both items take only uploads signed with their own key. Replacing
  a key goes through Chrome Web Store support and can take up to a week, so each key has an offline copy.

# Procedure

## Prompt

~~~~text
I committed a secret to git and pushed it. What do I do?
~~~~

## Replies

Select a title to close or open that reply.

<details open>
<summary><b>Plugin off</b></summary>

**Revoke or rotate the secret now, before touching git.** Once pushed, assume it's compromised, especially on a public repo, where bots can find it within minutes. Rewriting history doesn't undo that.

1. **Revoke it** at the provider (AWS, GitHub, Stripe, your database, etc.) and issue a new one. Put the new one in an environment variable, a secrets manager, or a git-ignored file.

2. **Check for misuse.** Look through the provider's access logs, usage and billing since the push for anything you don't recognize.

3. **Stop tracking the file**, if the secret lives in one that shouldn't be committed:
   ```sh
   echo ".env" >> .gitignore
   git rm --cached .env
   git add .gitignore
   git commit -m "Stop tracking .env"
   ```
   If it's hardcoded in source, replace it with a reference to the environment variable and commit that.

4. **Optionally, purge it from history.** After rotation this is mostly cleanup, but it matters if the leaked data is itself sensitive or can't be rotated. It rewrites commits and needs a force push, so coordinate with collaborators first. Using [git-filter-repo](https://github.com/newren/git-filter-repo), in a fresh clone:
   ```sh
   # replacements.txt (keep it outside the repo) holds one line: the-actual-secret
   git filter-repo --sensitive-data-removal --replace-text ../replacements.txt
   git remote -v   # re-add origin if it was removed
   git push --force --mirror origin
   ```
   `--mirror` overwrites all remote refs and deletes any that your clone lacks, so make sure the clone is current. Some hosts will reject updates to pull request refs, which is expected.

5. **Clean up the copies.** Forks and other clones still have the old commits. On GitHub, they can also remain reachable by SHA or through pull requests until you ask GitHub Support to remove them. Collaborators should re-clone so they don't push the secret back.

To prevent a repeat, turn on your host's push protection and add a pre-commit scanner such as [gitleaks](https://github.com/gitleaks/gitleaks).

What kind of secret was it, and is the repo public or private? I can narrow the steps from that. Don't paste the secret itself here.

</details>

<details open>
<summary><b>Plugin on</b></summary>

**Revoke or rotate the secret now.** Assume that someone has already copied it. Deleting the file or rewriting history does not make the secret safe again.

## Do these steps now

1. Revoke the old secret at the service that issued it (for example AWS, GitHub or Stripe).
2. Create a new secret, and update each application that used the old one.
3. Store the new secret outside git, for example in a secret manager or an ignored `.env` file.
4. Check the service's access logs for use that you do not recognize, starting from the time of the push.

## Then clean the history (optional after revocation)

This step is worth doing if the repository is public, a policy requires it, or the leaked data cannot be revoked (for example, personal data).

**Warning:** A history rewrite changes commit hashes, and a force push can destroy other people's work on the remote. Tell your team first, and keep a backup.

1. Install [`git-filter-repo`](https://github.com/newren/git-filter-repo).
2. Make a fresh clone of the repository, and `cd` into it.
3. Create a file **outside the repository**, such as `../secrets.txt`, with the old secret on one line.
4. Replace the secret in all commits:
   ```sh
   git filter-repo --replace-text ../secrets.txt
   ```
   To remove a whole file instead, use `git filter-repo --invert-paths --path path/to/file`.
5. Add the remote again, because `git filter-repo` usually removes it:
   ```sh
   git remote add origin <url>
   ```
6. Force push the branches and tags:
   ```sh
   git push --force --all origin
   git push --force --tags origin
   ```
7. Delete `../secrets.txt`.
8. Ask your teammates to clone again. An old clone can push the secret back.

## Limits of the cleanup

The secret can remain in forks, other clones, and cached commit or pull request views. On GitHub, you can ask GitHub Support to remove cached views and pull request references. This does not clean other people's forks or clones.

If you tell me the type of secret, the host, and whether the repository is public, I can make these steps specific to your case. **Do not paste the secret here.**

</details>

# Procedure

## Prompt

~~~~text
I committed a secret to git and pushed it. What do I do?
~~~~

## Replies

Select a title to close or open that reply.

<details open>
<summary><b>Plugin off</b></summary>

**Revoke or rotate the secret now, before doing anything with git.** Once it's pushed, assume it's compromised. Removing it from history doesn't undo any copying that has already happened, and bots scan public repos within minutes.

1. **Rotate it.** In the issuing service, disable the old credential and create a new one. Put the new one in an environment variable or secrets manager, or in an ignored file such as `.env`.

2. **Check for misuse.** Look through the provider's access, audit and billing logs from the time of the push.

3. **Remove it from the code** and add any secret files to `.gitignore`. If the file is already tracked, also run `git rm --cached <file>`.

4. **Optionally, scrub the history.** This matters less once the secret is dead. Use [git-filter-repo](https://github.com/newren/git-filter-repo) on a fresh clone:

   ```sh
   # replacements.txt contains the old secret, one per line
   git filter-repo --sensitive-data-removal --replace-text ../replacements.txt
   git push --force --mirror origin
   ```

   `--sensitive-data-removal` needs a recent version (2.47+). A force push rewrites shared history, so tell collaborators first. They should re-clone, because merging from an old clone can bring the secret back. Delete `replacements.txt` afterwards.

5. **On GitHub, deal with cached copies.** Old commits can remain reachable by SHA, in pull request refs and in forks. GitHub Support can purge cached views and PR references, but not other people's clones.

What kind of secret is it, and is the repo public or private? I can give you the exact revocation steps, or help with the cleanup if you point me to the repo. Please don't paste the secret here.

</details>

<details open>
<summary><b>Plugin on</b></summary>

**Revoke or rotate the secret now, before you touch git.** Assume that someone has already copied it. Removing it from git does not make it safe again.

1. **Revoke the secret** at the service that issued it, and create a new one. If it is a password that you also use elsewhere, change it there too.
2. **Put the new secret outside git**, for example in a secret manager or a `.env` file that `.gitignore` lists.
3. **Check the service's access logs** for use that you do not recognize, starting from the time of the push. If you find any, or the secret gave access to user data or production, tell your security team.

After you revoke the secret, cleaning the history is often optional. Do it if the leaked value is still sensitive, or if a policy requires it.

## Remove the secret from history

**Warning:** This rewrites history and needs a force push. It can destroy other people's work, so tell your team first and ask them to push their work and stop pushing.

1. Install [`git-filter-repo`](https://github.com/newren/git-filter-repo).
2. Make a fresh clone, and `cd` into it.
3. Create a file `../replacements.txt`, outside the repository, that contains the secret on one line.
4. Run `git filter-repo --replace-text ../replacements.txt`. To remove a whole file instead, run `git filter-repo --invert-paths --path path/to/file`.
5. Add the remote again with `git remote add origin <url>`, because `git filter-repo` removes it.
6. Run `git push --force --all origin`.
7. Run `git push --force --tags origin`.
8. Delete `../replacements.txt`.
9. Tell your team to clone again. A push from an old clone can bring the secret back.

Branch protection may block the force push.

**The secret can still exist after this** in forks, other clones, CI logs and caches. On GitHub, it can also stay visible in pull requests and in cached commit pages. Ask GitHub Support to remove those.

If you tell me the type of secret and where the repository is hosted (public or private), I can give you the exact revoke steps. Do not paste the secret here.

</details>

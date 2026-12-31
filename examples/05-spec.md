# Specification

## Prompt

~~~~text
Write an OpenSpec requirement with 2 scenarios: a user account locks after 5 failed logins in 10 minutes.
~~~~

## Replies

The "on" reply is from version 0.2.0. It is the first of 4 runs. The `## ADDED Requirements` heading is in 3 of the 4 replies, but not in this one. The rule that a locked account rejects logins is also in 3 of the 4 replies. Check that a specification is complete before you use it.

Select a title to close or open that reply.

<details open>
<summary><b>Plugin off</b></summary>

```markdown
## ADDED Requirements

### Requirement: Account lockout after repeated failed logins
The system SHALL lock a user account when 5 failed login attempts occur for that account within a rolling 10-minute window. While an account is locked, the system MUST reject login attempts for it, including attempts with correct credentials.

#### Scenario: Fifth failed attempt within the window locks the account
- **GIVEN** an unlocked account with 4 failed login attempts in the last 10 minutes
- **WHEN** a fifth login attempt fails
- **THEN** the system locks the account
- **AND** a subsequent login attempt with the correct password is rejected

#### Scenario: Failures spread beyond the window do not lock the account
- **GIVEN** an unlocked account with 4 failed login attempts, the oldest made more than 10 minutes ago and the other 3 within the last 10 minutes
- **WHEN** another login attempt fails
- **THEN** the account remains unlocked
- **AND** a subsequent login attempt with the correct password succeeds
```

The requirement doesn't say how a lock ends (after a timeout, by password reset, or by an admin), so I left that out. You'll probably want to specify it before implementing.

</details>

<details open>
<summary><b>Plugin on</b></summary>

### Requirement: Account lockout after failed logins

The system SHALL lock a user account when that account has 5 failed login attempts within 10 minutes. While the account is locked, the system SHALL reject each login attempt for that account.

#### Scenario: Fifth failed login within 10 minutes locks the account

- **WHEN** a user account has 4 failed login attempts in the last 10 minutes
- **AND** another login attempt for that account fails
- **THEN** the system SHALL lock the account
- **AND** the system SHALL reject subsequent login attempts, including attempts with the correct password

#### Scenario: Failed logins spread over more than 10 minutes do not lock the account

- **GIVEN** a user account is not locked and has 4 failed login attempts
- **AND** the oldest of these attempts is more than 10 minutes old
- **WHEN** another login attempt for that account fails
- **THEN** the system SHALL NOT lock the account

Your description does not say how a lock ends, so I did not specify it. Decide whether the lock expires after a set time, or needs a password reset or an administrator. Then add that behavior as a requirement.

</details>

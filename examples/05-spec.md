# Specification

## Prompt

~~~~text
Write an OpenSpec requirement with 2 scenarios: a user account locks after 5 failed logins in 10 minutes.
~~~~

## Replies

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

The system SHALL lock a user account after 5 failed login attempts for that account within 10 minutes.

#### Scenario: Fifth failed login within 10 minutes locks the account

- **GIVEN** an unlocked user account with 4 failed login attempts in the last 10 minutes
- **WHEN** a fifth login attempt for that account fails
- **THEN** the system SHALL lock the account

#### Scenario: Failed logins older than 10 minutes do not count

- **GIVEN** an unlocked user account with 4 failed login attempts, all more than 10 minutes old
- **WHEN** a new login attempt for that account fails
- **THEN** the system SHALL keep the account unlocked

This requirement does not specify how long the lock lasts or how a user unlocks the account. Add a separate requirement if you need to define this behavior.

</details>

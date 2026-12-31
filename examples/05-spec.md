# Specification

## Prompt

~~~~text
Write an OpenSpec requirement with 2 scenarios: a user account locks after 5 failed logins in 10 minutes.
~~~~

## Replies

The "on" reply is from version 0.2.0. It is the first of 6 runs. Check that a specification is complete before you use it.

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

## ADDED Requirements

### Requirement: Account lock after repeated failed logins
The system SHALL lock a user account when the account has 5 failed login attempts within 10 minutes.

#### Scenario: Fifth failed login within 10 minutes
- **GIVEN** a user account has 4 failed login attempts in the last 10 minutes
- **WHEN** a fifth login attempt for that account fails
- **THEN** the system SHALL lock the account
- **AND** the system SHALL reject subsequent login attempts while the account is locked, including attempts with the correct password

#### Scenario: Failed logins spread over more than 10 minutes
- **GIVEN** a user account has 4 failed login attempts, and the oldest attempt is more than 10 minutes old
- **AND** the other 3 attempts are within the last 10 minutes
- **WHEN** another login attempt for that account fails
- **THEN** the system SHALL NOT lock the account

I assumed that the 10 minutes is a rolling window and that a locked account also rejects the correct password. The requirement does not say how the account unlocks (after a set time, by password reset, or by an administrator), so decide that and add it as a separate requirement.

</details>

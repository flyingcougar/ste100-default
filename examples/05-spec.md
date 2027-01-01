# Specification

## Prompt

~~~~text
Write an OpenSpec requirement with 2 scenarios: a user account locks after 5 failed logins in 10 minutes.
~~~~

## Replies

Check that a specification is complete before you use it.

Select a title to close or open that reply.

<details open>
<summary><b>Plugin off</b></summary>

## Requirement

### Requirement: Account lockout after repeated failed logins

The system SHALL lock a user account when 5 failed login attempts for that account occur within a 10-minute window. While the account is locked, the system SHALL reject every login attempt for it, including attempts with correct credentials.

#### Scenario: Fifth failure within the window locks the account

- **GIVEN** an unlocked user account with 4 failed login attempts in the past 10 minutes
- **WHEN** a fifth login attempt for that account fails
- **THEN** the system locks the account
- **AND** a subsequent login attempt with the correct password is rejected

#### Scenario: Failures spread beyond the window do not lock the account

- **GIVEN** an unlocked user account with 4 failed login attempts, the oldest more than 10 minutes ago
- **AND** the other 3 within the past 10 minutes
- **WHEN** another login attempt for that account fails
- **THEN** the account remains unlocked
- **AND** a subsequent login attempt with the correct password succeeds

Your description doesn't say how a lock ends (after a set time, by password reset or by an admin), so I left it out. You'll probably want a separate requirement for that. In a change delta, place this block under `## ADDED Requirements`.

</details>

<details open>
<summary><b>Plugin on</b></summary>

## ADDED Requirements

### Requirement: Account lockout after failed logins
The system SHALL lock a user account when 5 failed login attempts occur for that account within a 10-minute period.

#### Scenario: Fifth failed login within 10 minutes
- **WHEN** an account has 4 failed login attempts in the last 10 minutes
- **AND** another login attempt for that account fails
- **THEN** the system SHALL lock the account
- **AND** the system SHALL reject subsequent login attempts for that account, including attempts with the correct password

#### Scenario: Failed logins spread over more than 10 minutes
- **WHEN** an account has 4 failed login attempts, and the oldest is more than 10 minutes old
- **AND** another login attempt for that account fails
- **THEN** the system SHALL NOT lock the account

Your request does not say how an account gets unlocked (for example, after a set time or by an administrator), so the requirement does not cover it. Define this before implementation, because an attacker can use the lockout to block a real user on purpose.

</details>

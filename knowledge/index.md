# Fortinet Domain Knowledge Index

Use this index to understand which manual contains the business logic you need.

## 1. FortiIdentity Cloud (FIC) - @knowledge/fic.md
**Primary Purpose**: Cloud-managed Multi-Factor Authentication (MFA) service.
**Key Topics**:
- **Licensing**: SKUs, trial periods, user quotas.
- **Quickstart**: Registering FortiGate/FortiAuthenticator for FIC.
- **MFA Methods**: FortiToken Mobile (FTM), Physical Tokens (FTK), SMS, and Email.
- **User Management**: Onboarding users, batch-adding, auto-alias by email.
- **Application Integration**: SAML/OIDC Proxy, SCIM integration, Adaptive Authentication.
- **Portal Configuration**: End-user portal setup, custom branding.

## 2. FortiToken Mobile (FTM) - @knowledge/ftm.md
**Primary Purpose**: Mobile application for generating OTPs and receiving push notifications.
**Key Topics**:
- **Activation**: QR code scanning, manual entry of activation codes.
- **Token Types**: TOTP (Time-based), HOTP (Event-based), Third-party tokens (Google, Microsoft).
- **Features**: Push notifications (Approve/Deny), copying OTPs, token transfer between devices.
- **OS Support**: iOS, Android, and Windows specific behaviors.
- **Troubleshooting**: Activation failures, synchronization issues (Time drift).

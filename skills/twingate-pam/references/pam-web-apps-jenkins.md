---
source: https://www.twingate.com/docs/pam-web-apps-jenkins
type: docs
fetched: 2026-12-27
source_version: 975f9258028e28ab62424303309216c854fc1590e9f6649ffe232ba1db52908b
trust: official
---

# Jenkins SSO with Twingate

## Summary
Twingate Privileged Access Management can drive both authentication and authorization in Jenkins using trusted headers injected by the Twingate Gateway. Three Jenkins plugins and one JCasC file are required, with no code changes. Twingate Groups map to Jenkins roles via Role-Based Strategy.

## Key Information
- Gateway injects `X-Forwarded-User` and `X-Forwarded-Groups` on every request.
- Reverse Proxy Auth realm reads the username and Groups (exposed as Jenkins "authorities").
- Role-Based Strategy matches authorities against role `entries` and grants permissions.
- Users are provisioned on first request, so there is no need to pre-create accounts.
- Moving a user between Twingate Groups changes their Jenkins access.
- Verified against `jenkins/jenkins:lts-jdk17`.

## Prerequisites
- Jenkins instance with administrator access (to install plugins and apply config).
- A Twingate Web App Resource for Jenkins, network-isolated so the Gateway is the only path to Jenkins.

## Step-by-Step
1. Install plugins (Manage Jenkins → Plugins, or bake into image):
   - `configuration-as-code`
   - `reverse-proxy-auth-plugin`
   - `role-strategy`
2. Apply this JCasC config:
```yaml
jenkins:
  securityRealm:
    reverseProxy:
      forwardedUser: "X-Forwarded-User"
      headerGroups: "X-Forwarded-Groups"
      headerGroupsDelimiter: ","
      disableLdapEmailResolver: true
  authorizationStrategy:
    roleBased:
      roles:
        global:
          - name: "admin"
            description: "Full administrative access (mapped from the 'jenkins-admin' group)."
            permissions:
              - "Overall/Administer"
            entries:
              - group: "jenkins-admin"
          - name: "viewer"
            description: "Read-only access (mapped from the 'jenkins-viewer' group)."
            permissions:
              - "Overall/Read"
              - "Job/Read"
              - "View/Read"
            entries:
              - group: "jenkins-viewer"
```
3. On the Jenkins Web App Resource, add request headers:
   - `X-Forwarded-User` = `{{username}}`
   - `X-Forwarded-Groups` = `{{groups}}`
4. Create Twingate Groups `jenkins-admin` and `jenkins-viewer` (or edit `entries` to match existing Group names).
5. To add a tier, add another role block with its own permissions and `entries`.

## Configuration Values
| Field | Value |
|---|---|
| `forwardedUser` | `X-Forwarded-User` |
| `headerGroups` | `X-Forwarded-Groups` |
| `headerGroupsDelimiter` | `,` |
| `jenkins-admin` → `admin` | Overall/Administer |
| `jenkins-viewer` → `viewer` | Overall/Read, Job/Read, View/Read |

## Gotchas
- Plugin ID is `reverse-proxy-auth-plugin`, not `reverse-proxy-auth` (the latter 404s in the update center).
- Use `headerGroups`, not `forwardedGroups`; `forwarded*` attributes are for display name and email.
- Use `entries` for Group assignment; the older `assignments` form is rejected as deprecated.
- Gateway joins `{{groups}}` with commas; the plugin default delimiter is `|`, which would read the whole list as one Group name.
- `{{groups}}` includes every Group granting access to the Resource, including broad ones like `Everyone`. Don't name role `entries` after broad Groups; use app-specific names.
- Groups matching no role entries get no permissions.
- Security: Jenkins trusts these headers from any client. Any direct network path to Jenkins allows forged user/Groups, so allow connections only from the Gateway.

## Related Docs
- Privileged Access for Web Apps and HTTP APIs (https://www.twingate.com/docs/pam-web-apps)
- Request headers section (https://www.twingate.com/docs/pam-web-apps#request-headers)
- Trusted proxy with identity headers (https://www.twingate.com/docs/pam-web-apps#trusted-proxy-with-identity-headers)
- Grafana integration guide (https://www.twingate.com/docs/pam-web-apps-grafana)
- Jenkins Configuration as Code (https://www.jenkins.io/projects/jcasc/)
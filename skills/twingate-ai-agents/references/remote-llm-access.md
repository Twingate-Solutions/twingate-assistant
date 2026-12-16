---
source: https://www.twingate.com/docs/remote-llm-access
type: docs
fetched: 2026-12-06
source_version: 08e1cf1c1f7ea763badc9ba6301137de693b282b46ce46e80285ef24e44180c2
trust: official
---

# Remote LLM Access with Twingate

## Summary
This page shows how to secure the connection between a local AI coding tool (Zed is the example) and a remote, self-hosted LLM (Ollama) using Twingate. The LLM server is never exposed to the public internet. A Twingate Connector on the server makes an outbound-only connection, and the local Twingate Client routes traffic to the private address.

## Key Information
- Architecture: local machine (AI coding tool + Twingate Client) → Twingate network → Connector on the LLM server → Ollama.
- The Connector makes outbound connections only, so no inbound firewall ports are needed.
- Ollama listens on `localhost:11434` by default, which the Connector cannot reach.
- Do **not** bind Ollama to `0.0.0.0` or expose it publicly. Bind it to the server's internal IP only.
- The example server is a Digital Ocean GPU droplet, but any cloud VM or physical Linux server works.
- The same approach works with any AI tool that sends model requests from your local machine.

## Prerequisites
- A Linux server to run the LLM (GPU recommended).
- A Twingate account.
- Twingate Client installed on the local machine (Windows, macOS, or Linux).
- An AI coding tool that supports Ollama or a custom OpenAI-compatible base URL.

## Step-by-Step
1. **Install Ollama on the server.** The page uses Ollama's own install script (`ollama.ai/install.sh`). Get it from the Ollama site rather than copying a pipe-to-shell command.
2. **Run a model:** `ollama run llama3`.
3. **Bind Ollama to the internal IP:**
   - Run `sudo systemctl edit ollama.service`.
   - Add:
     ```
     [Service]
     Environment="OLLAMA_HOST={internal_ip}:11434"
     ```
   - Run `sudo systemctl daemon-reload && sudo systemctl restart ollama`.
4. **In the Twingate admin console:**
   - Create a network and a Remote Network, choosing On-Premise or the matching cloud location.
   - Add a Connector and deploy it on the LLM server using the generated script. The setup script is hosted at `binaries.twingate.com/connector/setup.sh` and takes your tokens as environment variables.
   - Confirm the Connector shows as connected.
5. **Define a Resource:**
   - Label: e.g. `Ollama LLM`
   - Address: the server's internal IP
   - Port: `11434`
   - Protocol: TCP
6. **Assign users** to the Resource.
7. **On the local machine,** install the Twingate Client and sign in with the same identity provider.
8. **Configure the tool.** In Zed's `settings.json`:
   ```json
   {"language_models": {"ollama": {"api_url": "http://{internal_ip}:11434"}}}
   ```
9. **Select the model** (e.g. `llama3`) in Zed and use agent chat.

## Configuration Values
- `OLLAMA_HOST={internal_ip}:11434`: Ollama bind address.
- Connector variables: `TWINGATE_ACCESS_TOKEN`, `TWINGATE_REFRESH_TOKEN`, `TWINGATE_NETWORK`, `TWINGATE_LABEL_DEPLOYED_BY`.
- Ollama-style tools: `http://{internal_ip}:11434`.
- OpenAI-compatible tools: `http://{internal_ip}:11434/v1`.
- Zed: `language_models.ollama.api_url`.

## Gotchas
- If Ollama stays on localhost, the Connector cannot reach it.
- The tool must send requests from your local machine. Some tools, such as Cursor with its custom model setting, send requests from the vendor's servers. Those servers do not run the Twingate Client and cannot reach the private address.
- Connector tokens are unique to your account, so use the script generated in your console.
- The Twingate Client must be connected before the tool can reach the LLM.

## Related Docs
- Zed editor (https://zed.dev/)
- Ollama (https://ollama.ai/)
- Twingate website (https://www.twingate.com/)
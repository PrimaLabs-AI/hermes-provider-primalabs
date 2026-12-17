# PrimaLabs provider for Hermes Agent

Use PrimaLabs serverless models (Kimi K3.1 Pro and more) as a model provider in
[Hermes Agent](https://github.com/NousResearch/hermes-agent).

## Install

    hermes plugins install primalabs

Or, before the catalog entry is live, copy this folder to
`$HERMES_HOME/plugins/model-providers/primalabs/`.

## Set up

1. Get an API key at https://dashboard.primalabs.ai/signup
2. `export PRIMALABS_API_KEY=your-key`
3. Run `hermes model` and pick PrimaLabs, or start with `--provider primalabs`.

The model picker lists the models your key can use, read live from
`GET https://api.primalabs.ai/v1/models`. Model documentation:
https://docs.primalabs.ai/inference/models

## What this plugin does

- Registers one model provider profile. No tools, hooks, middleware, commands or
  background processes.
- Hermes sends your prompts, history, tool definitions and tool results to
  https://api.primalabs.ai/v1 (or `PRIMALABS_BASE_URL`) with your `PRIMALABS_API_KEY`.
- PrimaLabs does not store prompt or completion content. It keeps request metadata
  (model ID, timestamp, latency, token counts, key and account identifiers, HTTP
  status). Details: https://docs.primalabs.ai/platform/data-retention
- No telemetry, no self-updates, no dependencies beyond Hermes.

## License

MIT

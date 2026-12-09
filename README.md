# Cysuo (词元所) for Hermes

[Cysuo](https://cysuo.com/docs/introduction) connects developers with model and supplier resources through a unified API. This plugin connects Hermes to Cysuo's Guangzhou Chat Completions endpoint at `https://api.cysuo.com/v1`.

When enabled, Hermes sends conversation content, tool definitions and results, and your API Key to `api.cysuo.com` for model requests. The plugin itself does not read local files, store credentials, or make other network requests.

## Connect to Hermes

1. In the [Cysuo Developer Center](https://cysuo.com/docs/userguide/apikey), create a **Guangzhou** API Key and configure the chat models and supplier resources it may use. Beijing Keys are managed separately and do not apply to this endpoint.
2. Install the plugin:

   ```sh
   hermes plugins install juggleLee1/hermes-provider-cysuo --enable
   ```

3. Run `hermes model`, choose **Cysuo**, enter the Key when prompted for `CYSUO_API_KEY`, and select a model enabled for that Key.

See the [Cysuo API guide](https://cysuo.com/docs/api-reference/guide) for the endpoint and authentication details.

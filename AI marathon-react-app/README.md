# AI Prescription Agent React App

This is a React app (Vite-based) that replicates the UI/UX of prototype4.html. It is ready for local development and can be deployed to AWS Lambda using a serverless Node.js server (e.g., Express with serverless-http).

## Local Development

```bash
npm install
npm run dev
```

## Production Build

```bash
npm run build
```

The static files will be in the `dist/` folder.

## Deploying to AWS Lambda

To deploy as a serverless app:
1. Use a Node.js server (e.g., Express) to serve the static files from `dist/`.
2. Use `serverless-http` to wrap your Express app for AWS Lambda.
3. Deploy using the Serverless Framework, AWS SAM, or AWS CDK.

Example Express handler:
```js
const express = require('express');
const path = require('path');
const serverless = require('serverless-http');

const app = express();
const staticPath = path.join(__dirname, 'dist');
app.use(express.static(staticPath));
app.get('*', (req, res) => {
  res.sendFile(path.join(staticPath, 'index.html'));
});

module.exports.handler = serverless(app);
```

See the Serverless Framework docs for more details. 
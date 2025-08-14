FROM node:20-alpine
WORKDIR /app
COPY admin/package*.json ./
RUN npm ci || (npm init -y && npm i vite react react-dom && npm i -D @vitejs/plugin-react && \
    node -e "const fs=require('fs');fs.writeFileSync('index.html','<!doctype html><html><body><div id=app></div><script type=module src=/src/main.jsx></script></body></html>');fs.mkdirSync('src',{recursive:true});fs.writeFileSync('src/main.jsx','import React from \"react\";import {createRoot} from \"react-dom/client\";createRoot(document.getElementById(\"app\")).render(React.createElement(\"div\",null,\"Admin dev\"));'); \
    const pkg=require('./package.json');pkg.scripts={dev:'vite'};fs.writeFileSync('package.json',JSON.stringify(pkg,null,2));")
COPY admin ./
CMD ["npm","run","dev","--","--host","0.0.0.0","--port","5173","--base=/admin/"]

# 忘年会プロフィール交流アプリ

大忘年会での社員同士の交流を促進するレクリエーションアプリです。社員がプロフィールを共有し、QRコードを通じて他の社員のプロフィールを収集するゲーム形式のアプリケーションです。

## 概要

このアプリは社員が以下の手順で交流を楽しむためのものです：

1. **プロフィール入力**: 部署、名前、趣味を入力
2. **QRコード生成**: 入力したプロフィールがJSON化されQRコードとして表示
3. **プロフィール収集**: 他の社員のQRコードをスキャンしてプロフィールを集める
4. **コレクション確認**: 集めたプロフィールを一覧表示

## 画面構成

- **プロフィール入力画面**: 自分の部署・名前・趣味を入力
- **QRコード表示・スキャン画面**: 自分のQRコード表示と他者のQRコードスキャン機能
- **プロフィール一覧画面**: 収集したプロフィールの確認

## 技術仕様

React + TypeScript + Vite を使用して構築されています。

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Babel](https://babeljs.io/) for Fast Refresh
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/) for Fast Refresh

## Expanding the ESLint configuration

If you are developing a production application, we recommend updating the configuration to enable type-aware lint rules:

```js
export default tseslint.config([
  globalIgnores(['dist']),
  {
    files: ['**/*.{ts,tsx}'],
    extends: [
      // Other configs...

      // Remove tseslint.configs.recommended and replace with this
      ...tseslint.configs.recommendedTypeChecked,
      // Alternatively, use this for stricter rules
      ...tseslint.configs.strictTypeChecked,
      // Optionally, add this for stylistic rules
      ...tseslint.configs.stylisticTypeChecked,

      // Other configs...
    ],
    languageOptions: {
      parserOptions: {
        project: ['./tsconfig.node.json', './tsconfig.app.json'],
        tsconfigRootDir: import.meta.dirname,
      },
      // other options...
    },
  },
]);
```

You can also install [eslint-plugin-react-x](https://github.com/Rel1cx/eslint-react/tree/main/packages/plugins/eslint-plugin-react-x) and [eslint-plugin-react-dom](https://github.com/Rel1cx/eslint-react/tree/main/packages/plugins/eslint-plugin-react-dom) for React-specific lint rules:

```js
// eslint.config.js
import reactX from 'eslint-plugin-react-x';
import reactDom from 'eslint-plugin-react-dom';

export default tseslint.config([
  globalIgnores(['dist']),
  {
    files: ['**/*.{ts,tsx}'],
    extends: [
      // Other configs...
      // Enable lint rules for React
      reactX.configs['recommended-typescript'],
      // Enable lint rules for React DOM
      reactDom.configs.recommended,
    ],
    languageOptions: {
      parserOptions: {
        project: ['./tsconfig.node.json', './tsconfig.app.json'],
        tsconfigRootDir: import.meta.dirname,
      },
      // other options...
    },
  },
]);
```

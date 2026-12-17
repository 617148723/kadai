# Christmas Card

选择动画，输入对方的名字和留言，生成专属的圣诞祝福动画。打开时先出现一个写着对方名字的信封，点一下才开始播放。点「保存」会下载一个写好名字的 HTML，发给对方双击就能看。

双击 index.html 就能用浏览器打开。

## 文件

| 文件 | 内容 |
| --- | --- |
| index.html | 贺卡主页面：选择动画、输入文字、播放、保存 |
| card-layer.html | 所有动画共用的部分：祝福文字、按钮、音乐 |
| scenes/tree.html | 星光圣诞树 |
| scenes/flower.html | 冬日花束 |
| scenes/*.jpg | 选择画面用的预览图 |
| build.py | 把上面几个文件写进 index.html |

## 修改或加入动画

改完 scenes 里的文件或 card-layer.html 之后，要运行一次：

```bash
python3 build.py
```

加入同学的动画：

1. 把 HTML 和一张预览图（竖的，4:5 左右）放进 `scenes` 文件夹。
2. 在 index.html 的 `SCENES` 里加一行：
   ```js
   { file: 'scenes/xxx.html', image: 'scenes/xxx.jpg', title: '名字', note: '一句介绍' },
   ```
3. 运行 `python3 build.py`。

动画页面需要配合的地方：

- 动画开始时调用 `sceneStarted()`（显示祝福文字、开始音乐）
- 写一个 `window.replayScene = function () { ... }`，从头播放
- 在 `<body>` 上设定（可省略）：
  - `data-wish-delay="7"`：几秒后出现祝福文字
  - `data-wish-title="yes"`：文字上方用手写笔迹写出 “Merry Christmas”
- 自带音乐时，在页面里写 `window.SCENE_MUSIC = { src: "data:audio/mpeg;base64,..." }`
  （要循环的话再加 `loopStart`、`loopEnd`，单位是秒）。没有的话会用简单的八音盒音乐。

## 音乐

- 星光圣诞树：原作品的完整版配乐（钢琴、钟琴、弦乐和星光、烟花音效）20 秒，之后接一段 10 秒的八音盒循环。
- 冬日花束：新写的华尔兹，和花束的动画对齐。前 9.6 秒是开场，之后 14.4 秒一段无缝循环。

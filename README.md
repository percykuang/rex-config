# rex-config

个人 Rex 终端配置，仓库本身就是 `~/.config/rex` 目录。

Rex 的配置分在两处，这里都收着：

| 文件 | 内容 | Rex 从哪读 |
| --- | --- | --- |
| `init.lua` | 快捷键（`rex.bind`）、服务端设置（`rex.set`） | 直接读这个文件 |
| `app-preferences.json` | 主题、终端字体、光标、标签页、侧边栏等界面设置 | macOS 偏好设置（`com.superlogical.rex`），用 `prefs.py` 导入导出 |

`init.lua` 管不了界面设置：例如 `rex.set("terminal.cursor.style", …)` 会被 `rex config check` 报为未知设置，所以光标、字体这些只能存在偏好设置里。

## 新电脑上使用

1. 安装 Rex。
2. 拉取配置：

   ```bash
   [ -d ~/.config/rex ] && mv ~/.config/rex ~/.config/rex.bak-$(date +%Y%m%d)
   git clone ssh://git@ssh.github.com:443/percykuang/rex-config.git ~/.config/rex
   ```

3. **完全退出 Rex**，导入界面设置，再打开 Rex：

   ```bash
   ~/.config/rex/prefs.py import --dry-run   # 先看会写哪些值
   ~/.config/rex/prefs.py import
   ```

4. 字体需另装：终端用 **Input**。

## 当前设置

- 光标：实心方块、不闪烁、强制使用（程序不能改形状）
- 终端字体：Input 14 号
- 主题：跟随系统，浅色 alpine-milk / 深色 merino-dark
- 标签页：竖排；侧边栏在左

## 日常同步

在 Rex 设置里改了界面选项后，先导出再提交：

```bash
cd ~/.config/rex && ./prefs.py export && git add -A && git commit -m "update" && git push
cd ~/.config/rex && git pull && ./prefs.py import   # 其他电脑：拉取后退出 Rex 再导入
```

改 `init.lua` 后运行 `rex config check` 检查，再在 Rex 里 Reload Config。

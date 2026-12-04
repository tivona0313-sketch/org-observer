# 组织前沿

科技公司组织、人才、文化与 AI 资讯网站。

网站地址：https://tivona0313-sketch.github.io/org-observer/

## 订阅更新

配置 GitHub Actions 后，计划在北京时间每天 00:17、06:17、12:17、18:17 检查微软、Google、OpenAI、Meta 四个官方 RSS 并重新发布。日常任务使用免费的本地 Argos 模型生成基础双语译文，不调用付费 API；高质量翻译和正文提取在余额可用时手动运行。GitHub 排队可能延迟；运行状态以仓库 Actions 为准。

- 单个来源失败保留旧内容与最近成功时间；全部来源失败时保留原站。付费翻译服务不可用不会阻断日常 RSS 更新与免费基础译文。
- 新资讯默认以免费基础译文呈现双语；充值后可手动运行高质量翻译更新标题、摘要与阅读详情。
- 阅读页新增核心观点提炼、可溯源的原文段落及完整中文译文，支持中文、中英对照、原文三种阅读模式。正文按需加载，无需跳出网站。
- 正文使用 Defuddle 清理导航广告，保留文字、小标题和列表；图片、视频及交互内容保留在原站。核心观点为自动选择的原文关键句，附段落定位。
- 来源拒绝访问、正文不足或翻译未完成时明确显示状态，不以摘要冒充全文。已成功获取的正文会缓存保留。
- 57 篇补采正文保存公开来源快照，优先使用官方双语内容；正文区区分官方译文、官方内容加 AI 补译及 AI 译文，并提供官方中文链接。云端定时任务保留成功正文，后续新文继续自动尝试抓取和翻译。
- 关键词初筛；最多累计保留 500 条候选，9 篇精选原始内容不自动改写。
- 翻译优先使用配置的 OpenAI 兼容高质量模型，带上下文和组织/AI 术语表；没有密钥时使用 Argos Open Tech 1.9 离线模型。不同模型的缓存不会混用；官方双语正文保持原样。
- 网页刷新读取已发布数据；手动操作在 Actions 运行 `Fetch news / translate and publish`，并选择 `fetch`、`free-translate` 或 `translate`。
- 收藏、阅读记录和学习笔记仅保存在访问者自己的浏览器，不上传到仓库。

## 文件与维护

`org-news-public` 是唯一发布目录。`org-news/server.py` 提供 RSS 读取与分类；`scripts/update_feed.py` 执行不含翻译的单次采集；`scripts/update_translations.py` 按需翻译当前快照；`.github/workflows/update.yml` 负责定时抓取、手动翻译与 Pages 发布。详细部署说明见 [GITHUB-ACTIONS.md](GITHUB-ACTIONS.md)。

```sh
python3 scripts/update_feed.py
# 模型余额可用时：
python3 scripts/update_translations.py
python3 -m http.server 8767 --directory org-news-public
```

打开 http://localhost:8767。需要 Python 3.9+ 和 Node.js 22+。首次运行前执行 `npm ci --prefix scripts`、`python3 -m pip install -r scripts/requirements-content.txt`、`python3 scripts/offline_translate.py` 安装正文提取和离线翻译依赖。模型缓存在用户缓存目录，云端由 Actions cache 保留。

修改定时时间时同步修改 workflow cron 和 `scripts/update_feed.py` 的 `next_schedule`。`main` 是默认分支，工作流需要 contents 写权限和 Pages 发布权限；限制直接写入分支的规则可能导致快照保存失败。

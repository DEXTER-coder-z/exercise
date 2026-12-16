command = 'pause'
# 用 match / case 匹配 command，四种指令各打印对应文字
# 别忘了用 case _ 兜底打印「未知指令」
match command:
    case 'start':
        print('启动')
    case 'stop':
        print('停止')
    case 'pause':
        print('暂停')
    case _:
        print('未知指令')

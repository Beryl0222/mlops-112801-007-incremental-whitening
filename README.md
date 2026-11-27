# 在线白化矩阵交换

滑动观测与矩阵求解端共用批、通道对、应用视图和重放契约。

数据为合成记录，不依赖设备或在线服务。字段和单位见《交换约定》。
数据文件为 `fixtures/whitening.json`。当前可运行的检查核对这些输入及 NumPy 环境。

使用 Python 3.11。在未预装依赖的机器上先运行 `python -m pip install -r requirements.txt`。
在项目根目录执行 `python -m unittest discover -s tests -v`。

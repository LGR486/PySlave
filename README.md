# Modbus TCP Slave 仿真器 (PyQt5 + pymodbus)

基于 Python + PyQt5 + pymodbus 开发的轻量级 Modbus TCP 从站仿真工具，用于配合 C# 上位机进行通信联调、波形与噪声异常测试。

## 功能特性
- 支持自定义寄存器波形模式：正弦波 / 随机噪声 / 阶跃 / 固定值
- GUI 实时监控寄存器变化
- 支持启动/停止服务，释放端口
- 分层架构：Core 数据/通信层与 UI 展示层解耦

## 分层结构
- `core/register_model.py`：寄存器模型与波形生成算法
- `core/tcp_server.py`：封装 pymodbus TCP Server，负责启动/停止与写入寄存器
- `ui/view_model.py`：桥接层，定时驱动数据更新
- `ui/main_window.py`：PyQt5 界面层，仅负责展示与交互

## 运行方式
1. 安装依赖：
   ```bash
   pip install pymodbus==2.5.3 PyQt5
2. 启动：
    ```bash
   python main.py
3. 默认监听 127.0.0.1:502，在 C# 上位机中连接相同 IP 即可联调。

## 运行截图
![img.png](img.png)
![img_1.png](img_1.png)
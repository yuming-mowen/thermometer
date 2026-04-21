# 温度测量电路项目

## 项目描述

这是一个温度测量电路的设计与实现项目，包括模拟电路仿真、PCB板设计、串口通信及数据可视化。项目旨在通过硬件电路采集温度数据，并通过Python程序进行实时绘图显示。

## 文件结构

```
测试过程/          # 测试过程相关文件
相关文件/           # 项目相关文件
    串口接受及绘图.py    # Python脚本，用于串口数据接收和绘图
    模拟电路仿真.TSC    # 模拟电路仿真文件
    使用电子元件及封装.csv  # 电子元件及封装列表
    gerber/             # Gerber文件，用于PCB制造
        temperature-B_Cu.gbr          # 底层铜层
        temperature-B_Mask.gbr        # 底层阻焊层
        temperature-B_Paste.gbr       # 底层锡膏层
        temperature-B_Silkscreen.gbr  # 底层丝印层
        temperature-Edge_Cuts.gbr     # 板边切割
        temperature-F_Cu.gbr          # 顶层铜层
        temperature-F_Mask.gbr        # 顶层阻焊层
        temperature-F_Paste.gbr       # 顶层锡膏层
        temperature-F_Silkscreen.gbr  # 顶层丝印层
        temperature-job.gbrjob        # Gerber作业文件
        temperature-NPTH.drl          # 非通孔钻孔文件
        temperature-PTH.drl           # 通孔钻孔文件
```

## 安装与依赖

### 硬件要求
- 温度传感器电路板（基于Gerber文件制造）
- 串口通信设备（如Arduino或类似微控制器）

### 软件依赖
- Python 3.x
- 串口通信库：`pyserial`
- 数据可视化库：`matplotlib`

安装依赖：
```bash
pip install pyserial matplotlib
```

## 使用方法

1. **硬件组装**：
   - 根据Gerber文件制造PCB板。
   - 焊接电子元件（参考`使用电子元件及封装.csv`）。

2. **电路仿真**：
   - 使用TINA或类似软件打开`模拟电路仿真.TSC`进行仿真测试。

3. **数据采集与可视化**：
   - 运行`串口接受及绘图.py`脚本。
   - 确保串口设备连接正确，脚本会自动检测并开始接收数据。
   - 数据将实时绘制在图表中。

## 测试过程

测试相关文件位于`测试过程/`文件夹中。请参考该文件夹内的文档进行硬件测试和验证。

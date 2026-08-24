# WRF Domain Visualization

通过读取`namelist.wps`快速可视化`WRF`的模式区域配置。

## 快速开始

将`namelist.wps`放入`namelists`目录下，按需修改`run.py`里的相关参数并运行脚本（`name`与`namelists`里的文件名保持一致），结果将会保存在`images`文件夹下。

## 参数说明

|名称|含义|
|:--:|:--:|
|`name`|`namelists`与`images`下的文件名|
|`domain`|右侧子图的外层嵌套域编号|
|`maxdom`|最大嵌套域数量|
|`wspace`|子图水平间距|
|`xyintervals`|经纬度刻度间隔，按最外层域编号进行索引|
|`width_ratios`|子图的宽度比例|
|`dpi`|保存图片的分辨率|

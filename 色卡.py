import colorsys
import random

def generate_macaron_colors(n=200):
    colors = []
    # 定义柔和马卡龙色的色调范围（H）[0~1]，覆盖粉红、橙黄、绿色、蓝紫
    hue_ranges = [
        (0.95, 1.0),  # 近红-粉色
        (0.0, 0.05),  # 红-粉色交界
        (0.08, 0.15), # 橙黄
        (0.25, 0.4),  # 绿色系
        (0.5, 0.65),  # 蓝绿色系
        (0.7, 0.8),   # 紫罗兰
    ]
    for _ in range(n):
        # 随机选一个色调区间
        hr = random.choice(hue_ranges)
        h = random.uniform(hr[0], hr[1])
        # 饱和度控制在0.3~0.6，保证柔和感
        s = random.uniform(0.3, 0.6)
        # 亮度控制在0.75~0.95，保证浅色调
        l = random.uniform(0.75, 0.95)
        # HLS转RGB
        r, g, b = colorsys.hls_to_rgb(h, l, s)
        # 转16进制
        hex_color = '#{:02X}{:02X}{:02X}'.format(int(r*255), int(g*255), int(b*255))
        colors.append(hex_color)
    return colors

macaron_200 = generate_macaron_colors(200)
print(macaron_200)
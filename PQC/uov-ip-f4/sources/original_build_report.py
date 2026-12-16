from pathlib import Path
import os
import re
os.environ.setdefault('MPLCONFIGDIR', '/tmp/f4-report-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

OUT = Path(__file__).resolve().parent
FONT = FontProperties(family=['DejaVu Sans', 'Droid Sans Fallback'])
plt.rcParams.update({'pdf.fonttype': 42, 'mathtext.fontset': 'dejavusans'})
fig = plt.figure(figsize=(8.2677, 11.6929), facecolor='white', dpi=150)
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
left, right, y = .065, .935, .95

def line(text, size=10.4, color='#202b35', gap=.019):
    global y
    fig.text(left, y, text, fontproperties=FONT, fontsize=size, color=color, va='top')
    y -= gap

def para(text, size=10.4):
    global y
    fp = FONT.copy()
    fp.set_size(size)
    max_width = (right-left)*fig.bbox.width
    current = ''
    for char in re.findall(r'[A-Za-z0-9ω][A-Za-z0-9ω.*⁰¹²³⁴⁵⁶⁷⁸⁹ᵐ₂₅₆–−-]*|.', text):
        candidate = current + char
        width = renderer.get_text_width_height_descent(candidate, fp, False)[0]
        if width > max_width and current and char not in '，。；：、）》”：':
            line(current, size)
            current = char
        else:
            current = candidate
    if current:
        line(current, size)
    y -= .008

def heading(text):
    global y
    y -= .009
    line(text, 12, '#174e72', .031)


def table(headers, rows, widths, row_height=.037, size=9):
    global y
    top = y
    bounds = [left]
    for w in widths:
        bounds.append(bounds[-1] + (right-left)*w)
    def rule(pos, color='#bdcbd3', lw=.6):
        fig.add_artist(plt.Line2D([left, right], [pos, pos], transform=fig.transFigure, color=color, lw=lw))
    rule(top, '#174e72', 1)
    for i, row in enumerate([headers]+rows):
        cy = top - row_height*(i+.5)
        if i == 0:
            fig.add_artist(plt.Rectangle((left, top-row_height), right-left, row_height, transform=fig.transFigure, color='#edf3f6', zorder=-1))
        for j, txt in enumerate(row):
            fig.text(bounds[j]+.008 if j == 0 else (bounds[j]+bounds[j+1])/2,
                     cy, txt, ha='left' if j == 0 else 'center', va='center',
                     fontproperties=FONT, fontsize=size, color='#174e72' if i == 0 else '#202b35')
        if i == 0:
            rule(top-row_height)
    y = top-row_height*(len(rows)+1)
    rule(y, '#174e72', 1)
    y -= .018

line('MQ 方程组 F4 算法复杂度：研究结果报告', 18, '#123c55', .044)
line('On the Complexity of the F4 Algorithm for MQ Systems', 10, '#566673', .035)

heading('UOV：uov-Ip 参数估计')
para('在论文的方形结构假设下，取 ω = 2.81，uov-Ip 的齐次学习与仿射重放合计约需：')
line('2¹²⁸·⁹⁶ 次域运算  /  2¹³⁶·⁰⁵ 个等效逻辑门', 12, '#174e72', .037)
para('此前最优估计（论文所比较的已发表结果）为 PWXL 的 2¹⁴⁶（RAM 模型，UOV 规范表 5）。本文矩阵运算估计为 2¹³⁶·⁰⁵ 等效门，低于 2¹⁴³ 门安全界；两者采用不同成本口径。')

heading('表 1　方形齐次二次系统的渐近复杂度比较')
para('忽略关于 m 的多项式因子；ω = 2.81 时，域运算量记为 2ᶜᵐ。', 9.2)
a = r'$(3\sqrt{3}/2)^m$'
table(['分析方法', '峰值行数', '峰值列数', 'MS 假设', '预给轨迹', '指数 c'], [
    ['Macaulay', r'$4^m$', r'$4^m$', '否', '否', '5.6200'],
    ['KNS', a, r'$4^m$', '是', '是', '3.7829'],
    ['KNS（有限和）', a, r'$4^m$', '是', '是', '3.5649'],
    ['本文：Lefschetz', a, a, '否', '否', '3.5649'],
    ['本文：可达性', r'$2^m$', r'$2^m$', '是', '否', '2.8100'],
], [.255, .19, .19, .12, .12, .125], row_height=.030, size=9)
para('MS 指 Moreno–Socías 的 almost-revlex 假设。本文计入所有零约化，无需预给轨迹；在 MS 假设下，峰值宽度的指数增长率为 2ᵐ。', 9.2)

heading('表 2　almost-revlex 假设下的峰值矩阵规模界')
table(['系统类型', '峰值列数 W', '峰值行数 R'], [
    ['方形齐次', r'$\frac{2^m}{32}\leq W_m^{\mathrm{h}}\leq256m2^m$', r'$\frac{2^m}{4m^{3/2}}\leq R_m^{\mathrm{h}}\leq512m^{3/2}2^m$'],
    ['方形仿射', r'$\frac{\sqrt{m}\,2^m}{32}\leq W_m^{\mathrm{a}}\leq256m^{3/2}2^m$', r'$\frac{2^m}{4m^{3/2}}\leq R_m^{\mathrm{a}}\leq512m^{3/2}2^m$'],
    ['超定齐次', r'$\frac{P}{m}\leq W_{m,s}^{\mathrm{h}}\leq m^3P$', r'$\frac{P}{m}\leq R_{m,s}^{\mathrm{h}}\leq2m^3P$'],
], [.17, .405, .425], row_height=.045, size=9.1)
para('m 为变量数，s 为方程数。方形系统为特征零域上的泛型系统，m ≥ 5；超定系统满足论文的截断 Hilbert 轮廓，m ≥ 2 且 m < s ≤ m(m+1)/2。', 9.2)
line(r'$P=\max_t\,[z^t]\,[(1-z)^{s-m}(1+z)^s]_+$', 10, gap=.03)
para('上式在首个非正系数处截断；行数包括输入消元、关键对两半及约化器行。', 9.2)

assert y > .065, f'Content too long: {y}'
fig.text(left, .055, '来源：论文引言两表及 UOV 参数分析。多数主要结果已在 Lean 中形式化。', fontproperties=FONT, fontsize=8.5, color='#687782')
fig.savefig(OUT/'f4_results_report.pdf', metadata={'Title': 'MQ 方程组 F4 算法复杂度：研究结果报告', 'Author': '', 'Subject': 'UOV 估计与主要理论结果'})
fig.savefig(OUT/'f4_results_report.png', dpi=120)
print(f'Created one-page PDF; content bottom = {y:.3f}')

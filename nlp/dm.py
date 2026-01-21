import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# --- 设置绘图风格 ---
sns.set_theme(style="whitegrid")

# --- 关键修改：中文字体适配设置 ---
# 依次尝试常见的中文系统字体，适配 Windows/Mac/Linux
plt.rcParams['font.sans-serif'] = [
    'SimHei',  # Windows 中文黑体
    'Microsoft YaHei',  # Windows 微软雅黑
    'Arial Unicode MS',  # Mac 通用
    'Heiti TC',  # Mac 黑体
    'WenQuanYi Micro Hei',  # Linux 文泉驿
    'sans-serif'  # 兜底
]
# 解决负号显示为方块的问题
plt.rcParams['axes.unicode_minus'] = False


# --- 图表 1: 24点游戏成功率对比 ---
def plot_game_of_24():
    data = {
        '方法': ['IO 提示', 'CoT 提示', 'ToT (b=1)', 'ToT (b=5)'],
        '成功率(%)': [7.3, 4.0, 45.0, 74.0]
    }
    df = pd.DataFrame(data)

    plt.figure(figsize=(10, 6))
    # 使用 Viridis 配色，这是学术论文常用的配色
    ax = sns.barplot(x='方法', y='成功率(%)', data=df, palette="viridis")

    # 在柱状图上方添加数值标签
    for p in ax.patches:
        ax.annotate(f'{p.get_height()}%', (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='center', fontsize=12, color='black', xytext=(0, 5),
                    textcoords='offset points')

    plt.title('24点游戏：不同方法的成功率对比', fontsize=16)
    plt.ylabel('成功率 (%)', fontsize=12)
    plt.xlabel('提示方法', fontsize=12)
    plt.ylim(0, 85)  # 设置Y轴范围留出顶部空间
    plt.tight_layout()
    plt.savefig('game_of_24_success.png', dpi=600, bbox_inches='tight')
    plt.close()
    print("已生成: game_of_24_success.png")


# --- 图表 2: 消融实验热力图 (生成器 vs 评估器) ---
def plot_ablation_heatmap():
    # 数据矩阵：行是生成器模型，列是评估器模型
    # 数据来源: [[GPT-4 Gen, GPT-3.5 Gen], [GPT-4 Eval, GPT-3.5 Eval]]
    # 对应值: [[74, 64], [31, 19]]
    # 注意：这里需要根据论文逻辑构建矩阵，行=生成器，列=评估器

    data = np.array([[74, 64], [31, 19]])

    # 创建 DataFrame，行索引和列名改为中文
    df_heatmap = pd.DataFrame(data,
                              index=['GPT-4', 'GPT-3.5'],
                              columns=['GPT-4', 'GPT-3.5'])

    plt.figure(figsize=(8, 6))
    # annot=True 显示数值, fmt="d" 整数格式, cmap 颜色映射
    sns.heatmap(df_heatmap, annot=True, fmt="d", cmap="YlGnBu",
                cbar_kws={'label': '成功率 (%)'},
                annot_kws={"size": 16})

    plt.title('消融实验：生成器 vs. 评估器 性能分析', fontsize=16)
    plt.ylabel('生成器模型 (Generator)', fontsize=12)
    plt.xlabel('评估器模型 (Evaluator)', fontsize=12)
    plt.tight_layout()
    plt.savefig('ablation_study_heatmap.png', dpi=600, bbox_inches='tight')
    plt.close()
    print("已生成: ablation_study_heatmap.png")


# --- 图表 3: 迷你填字游戏 单词级成功率 ---
def plot_crosswords_success():
    data = {
        '方法': ['IO 提示', 'CoT 提示', 'ToT (本文)'],
        '单词级成功率(%)': [14.0, 15.6, 60.0]
    }
    df = pd.DataFrame(data)

    plt.figure(figsize=(8, 6))
    ax = sns.barplot(x='方法', y='单词级成功率(%)', data=df, palette="magma")

    for p in ax.patches:
        ax.annotate(f'{p.get_height()}%', (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='center', fontsize=12, color='black', xytext=(0, 5),
                    textcoords='offset points')

    plt.title('迷你填字游戏：单词级成功率对比', fontsize=16)
    plt.ylabel('成功率 (%)', fontsize=12)
    plt.xlabel('方法', fontsize=12)
    plt.ylim(0, 70)
    plt.tight_layout()
    plt.savefig('crosswords_success.png', dpi=600, bbox_inches='tight')
    plt.close()
    print("已生成: crosswords_success.png")


# 运行所有绘图函数
if __name__ == "__main__":
    plot_game_of_24()
    plot_ablation_heatmap()
    plot_crosswords_success()
    print("所有图表已生成完毕。")
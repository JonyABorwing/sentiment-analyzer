import click
import pandas as pd
from pathlib import Path
from loguru import logger
from analyzer import analyze_sentiment
import sys

def setup_logging():
    logger.remove()
    logger.add(sys.stderr, level="INFO")
    logger.add("sentiment_analysis.log", rotation="10 MB", level="DEBUG")

def process_file(input_path: Path, output_path: Path, text_column: str, progress_file: Path):
    # 读取已处理的行索引
    processed_indices = set()
    if progress_file.exists():
        with open(progress_file, "r") as f:
            for line in f:
                try:
                    processed_indices.add(int(line.strip()))
                except ValueError:
                    pass
        logger.info(f"发现进度文件，已跳过 {len(processed_indices)} 行")

    # 读取输入文件
    if input_path.suffix.lower() == ".csv":
        df = pd.read_csv(input_path)
    elif input_path.suffix.lower() == ".json":
        df = pd.read_json(input_path)
    else:
        logger.error("不支持的文件格式，请使用 .csv 或 .json")
        return

    # 检查文本列是否存在
    if text_column not in df.columns:
        logger.error(f"列 '{text_column}' 不存在。可用的列: {list(df.columns)}")
        return

    # 新增情感列
    if "sentiment" not in df.columns:
        df["sentiment"] = ""

    total = len(df)
    logger.info(f"共需处理 {total} 行")

    for idx, row in df.iterrows():
        if idx in processed_indices:
            continue
        text = row[text_column]
        try:
            sentiment = analyze_sentiment(text)
            df.at[idx, "sentiment"] = sentiment
            # 保存进度
            with open(progress_file, "a") as f:
                f.write(f"{idx}\n")
            logger.info(f"[{idx+1}/{total}] {text[:30]}... -> {sentiment}")
        except Exception as e:
            logger.error(f"行 {idx} 处理失败: {e}")
            # 不保存进度，下次重跑会重试这一行
            continue

    # 保存结果
    if output_path.suffix.lower() == ".csv":
        df.to_csv(output_path, index=False)
    elif output_path.suffix.lower() == ".json":
        df.to_json(output_path, orient="records", indent=2)
    else:
        logger.warning("输出文件后缀不是 .csv 或 .json，默认保存为 CSV")
        df.to_csv(output_path, index=False)

    logger.success(f"处理完成！结果已保存至 {output_path}")

@click.command()
@click.option("--input", "-i", required=True, help="输入文件路径 (.csv 或 .json)")
@click.option("--output", "-o", required=True, help="输出文件路径")
@click.option("--text-column", "-c", default="text", help="文本列名，默认为 'text'")
@click.option("--progress", "-p", default=".progress.txt", help="进度文件路径")
def main(input, output, text_column, progress):
    setup_logging()
    input_path = Path(input)
    output_path = Path(output)
    progress_path = Path(progress)

    if not input_path.exists():
        logger.error(f"输入文件不存在: {input_path}")
        return

    process_file(input_path, output_path, text_column, progress_path)

if __name__ == "__main__":
    main()
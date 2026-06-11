import openai
from tenacity import retry, stop_after_attempt, wait_exponential
from config import API_KEY, BASE_URL, MODEL_NAME, TIMEOUT

# 配置 OpenAI 客户端（兼容任意 Base URL）
openai.api_key = API_KEY
openai.base_url = BASE_URL
openai.default_timeout = TIMEOUT

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def analyze_sentiment(text: str) -> str:
    """
    调用配置的 LLM API 分析情感，返回 'positive', 'negative' 或 'neutral'
    """
    if not text or not isinstance(text, str):
        return "neutral"

    # 限制文本长度，避免过长
    text = text[:500]

    try:
        response = openai.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "你是一个情感分析助手。只输出一个词：positive, negative, 或 neutral。"},
                {"role": "user", "content": f"分析以下文本的情感：{text}"}
            ],
            temperature=0,
            max_tokens=10
        )
        result = response.choices[0].message.content.strip().lower()
        if result not in ["positive", "negative", "neutral"]:
            return "neutral"
        return result
    except Exception as e:
        # tenacity 会重试
        raise e
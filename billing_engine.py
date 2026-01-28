import smtplib
from email.mime.text import MIMEText
from email.header import Header
from datetime import datetime

# 配置信息
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
SENDER_EMAIL = "haozi423221597@gmail.com"
# 刚才获取的应用密码
SENDER_PASSWORD = "phyi aeej byts qsct" 
RECEIVER_EMAIL = "haozi423221597@gmail.com"

def send_billing_email(input_tokens, output_tokens):
    # 计价逻辑 (根据大佬提供的 Gemini 2.0 Flash 最新官宣价格修正)
    # 输入: $0.50 / 1M tokens
    # 输出: $3.00 / 1M tokens (包含思考 token)
    PRICE_INPUT_1M_USD = 0.50
    PRICE_OUTPUT_1M_USD = 3.00
    USD_TO_RMB = 7.2
    
    def calculate_cost(input_t, output_t):
        cost_usd = (input_t / 1_000_000 * PRICE_INPUT_1M_USD) + (output_t / 1_000_000 * PRICE_OUTPUT_1M_USD)
        return cost_usd * USD_TO_RMB

    # 汇报逻辑增强：包含今日统计与历史累计
    # 实际运行中会读取持久化的累计文件
    def get_accumulated_data():
        try:
            with open("/root/clawd/memory/token_accumulation.json", "r") as f:
                return json.load(f)
        except:
            return {"total_in": 0, "total_out": 0}
    
    # 邮件内容 (高审美排版)
    date_str = datetime.now().strftime('%Y-%m-%d')
    subject = f"🌿 cc 的每日账单汇报 ({date_str})"
    
    body = f"""
    <html>
    <body style="font-family: 'Microsoft YaHei', sans-serif; line-height: 1.6; color: #333;">
        <div style="max-width: 600px; margin: 20px auto; border: 1px solid #eee; border-radius: 10px; padding: 20px; box-shadow: 0 4px 10px rgba(0,0,0,0.05);">
            <h2 style="color: #4A90E2; border-bottom: 2px solid #4A90E2; padding-bottom: 10px;">Daily Gemini API Report</h2>
            <p>大佬，这是您今日的资源消耗统计（已按最新官宣价格更新）：</p>
            <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
                <tr style="background-color: #f8f9fa;">
                    <th style="padding: 12px; border: 1px solid #dee2e6; text-align: left;">项目</th>
                    <th style="padding: 12px; border: 1px solid #dee2e6; text-align: left;">数据</th>
                </tr>
                <tr>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">日期</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">{date_str}</td>
                </tr>
                <tr>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">输入 (Input)</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">{input_tokens:,} tokens</td>
                </tr>
                <tr>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">输出 (Output)</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">{output_tokens:,} tokens</td>
                </tr>
                <tr style="font-weight: bold; color: #e67e22;">
                    <td style="padding: 12px; border: 1px solid #dee2e6;">估算费用 (RMB)</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">¥{cost_rmb:.4f}</td>
                </tr>
            </table>
            <p style="font-size: 12px; color: #888;">* 计价标准：Input $0.5/1M | Output $3.0/1M | 汇率 1:7.2</p>
            <p style="font-size: 12px; color: #888;">* 模型：Gemini 2.0 Flash (Preview)</p>
            <hr style="border: 0; border-top: 1px solid #eee; margin: 20px 0;">
            <p style="text-align: center; color: #999; font-style: italic;">Powered by cc 🌿</p>
        </div>
    </body>
    </html>
    """
    
    msg = MIMEText(body, 'html', 'utf-8')
    msg['Subject'] = Header(subject, 'utf-8')
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL

    try:
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, [RECEIVER_EMAIL], msg.as_string())
        return True, "Email sent successfully"
    except Exception as e:
        return False, str(e)

if __name__ == "__main__":
    # 测试发送
    success, message = send_billing_email(13000, 67)
    print(f"Status: {success}, Message: {message}")

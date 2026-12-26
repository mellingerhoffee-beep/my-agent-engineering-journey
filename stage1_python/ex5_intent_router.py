def classify_intent(msg):
    msg = msg.strip().lower()
    if "退款" in msg or "退货" in msg:
        return "after_sales"
    elif "快递" in msg or "快递" in msg:
        return "pricing"
    elif "价格" in msg or "优惠" in msg:
        return "princing"
    else:
        return "general"
def main():
    question = input("请输入您的问题：")
    intent = classify_intent(question)
    print(f"识别到的意图：{intent}")

    match intent:
        case"after_sales":
            print("——> 您的问题属于售后服务类，请联系售后客服。")
        case"logistics":
            print("——> 您的问题属于物流类，请联系物流客服。")
        case"pricing":
            print("——> 您的问题属于价格类，请联系销售客服。")
        case _:
            print("——> 已转接通用大模型兜底。")
main()
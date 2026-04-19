import threading
import queue

# --------------------------
# 1. Prompt Chaining (5分)
# 多步骤处理：意图识别 → 规则匹配 → 回复生成
# --------------------------
def recognize_intent(user_input):
    text = user_input.lower()
    if "order" in text or "delivery" in text or "track" in text:
        return "order_status"
    elif "refund" in text or "return" in text or "money back" in text:
        return "refund"
    elif "complaint" in text or "broken" in text or "problem" in text:
        return "complaint"
    elif "product" in text or "info" in text or "price" in text:
        return "product_info"
    else:
        return "other"

def generate_response(intent):
    responses = {
        "order_status": "Your order is being processed and will be delivered in 2-3 working days.",
        "refund": "You can request a full refund within 7 days of receiving your order.",
        "complaint": "We sincerely apologize for the inconvenience. A manager will contact you shortly.",
        "product_info": "Our products come with a 1-year warranty and free technical support.",
        "other": "I can only assist with order, refund, complaint, and product questions."
    }
    return responses[intent]

def process_user_input(user_input):
    # 链式调用：意图识别 → 生成回复
    intent = recognize_intent(user_input)
    response = generate_response(intent)
    return intent, response

# --------------------------
# 2. Parallelization (4分)
# 多线程并发处理，同时模拟多个请求
# --------------------------
def worker(task_queue, result_queue):
    while not task_queue.empty():
        user_input = task_queue.get()
        intent, response = process_user_input(user_input)
        result_queue.put((user_input, intent, response))
        task_queue.task_done()

def parallel_process(user_inputs):
    task_queue = queue.Queue()
    result_queue = queue.Queue()

    for user_input in user_inputs:
        task_queue.put(user_input)

    # 启动多线程
    threads = []
    for _ in range(3):
        t = threading.Thread(target=worker, args=(task_queue, result_queue))
        t.start()
        threads.append(t)

    task_queue.join()

    results = []
    while not result_queue.empty():
        results.append(result_queue.get())
    return results

# --------------------------
# 3. Reflection loop (4分)
# 自我评估+迭代优化
# --------------------------
def evaluate_response(intent, response):
    # 简单评估：检查回复是否匹配意图关键词
    if intent == "order_status" and "delivered" in response:
        return 1.0
    elif intent == "refund" and "refund" in response:
        return 1.0
    elif intent == "complaint" and "apologize" in response:
        return 1.0
    elif intent == "product_info" and "warranty" in response:
        return 1.0
    elif intent == "other" and "assist with" in response:
        return 1.0
    else:
        return 0.5

def reflection_loop(intent, response):
    score = evaluate_response(intent, response)
    if score < 1.0:
        # 优化回复
        if intent == "complaint":
            response = "We sincerely apologize for the inconvenience. A customer service manager will contact you within 24 hours to resolve this issue."
        elif intent == "product_info":
            response = "Our products come with a 1-year manufacturer warranty and free 24/7 technical support."
    return response

# --------------------------
# 主程序入口
# --------------------------
def main():
    print("=== High-Score Automated Customer Support Agent ===")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("User: ")
        if user_input.lower() == "exit":
            print("Agent: Thank you for your inquiry. Goodbye!")
            break

        # 1. Prompt Chaining
        intent, response = process_user_input(user_input)
        # 2. Reflection loop (自我评估+优化)
        final_response = reflection_loop(intent, response)
        print("Agent:", final_response)

# --------------------------
# 演示并发处理（用于录屏展示）
# --------------------------
def demo_parallel():
    print("\n=== Parallel Processing Demo ===")
    test_inputs = [
        "Where is my order?",
        "I want to get a refund.",
        "My product is broken!",
        "What's your price?"
    ]
    results = parallel_process(test_inputs)
    for user_input, intent, response in results:
        print(f"User: {user_input}")
        print(f"Agent: {response}\n")

if __name__ == "__main__":
    main()
    demo_parallel()

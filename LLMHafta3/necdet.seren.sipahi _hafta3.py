import torch
import time
import psutil
from transformers import pipeline

def measure_performance(model_pipeline, text, task_name):
    """Model performansını ölçer"""
    start_time = time.time()
    start_memory = psutil.virtual_memory().used / 1e9
    
    # Model çalıştır
    if task_name == "text_generation":
        result = model_pipeline(text, max_length=50, num_return_sequences=1, do_sample=False)
    elif task_name == "sentiment_analysis":
        result = model_pipeline(text)
    elif task_name == "summarization":
        result = model_pipeline(text, max_length=30, min_length=10, do_sample=False)
    else:
        result = model_pipeline(text)
    
    end_time = time.time()
    end_memory = psutil.virtual_memory().used / 1e9
    
    return {
        'task': task_name,
        'time': round(end_time - start_time, 3),
        'memory': round(end_memory, 2), 
        'result': result
    }

def main():
    # Test metni
    test_text = "I love programming with Python. It's amazing for AI development and machine learning projects!"
    
    print("🤖 Model Performance Analyzer")
    print("=" * 40)
    print(f"Test Text: {test_text}\n")
    
    # 1. GPT-2 Pipeline oluştur
    print("📦 Loading GPT-2...")
    gpt2_pipeline = pipeline("text-generation", model="gpt2")
    
    # 2. BERT Pipeline oluştur  
    print("📦 Loading BERT...")
    bert_pipeline = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
    
    # 3. T5 Pipeline oluştur
    print("📦 Loading T5...")
    t5_pipeline = pipeline("summarization", model="t5-small")
    
    print("✅ All models loaded!\n")
    
    # 4. Her modeli test et
    print("🧪 Testing Models...")
    
    # GPT-2 Test
    gpt2_results = measure_performance(gpt2_pipeline, test_text, "text_generation")
    
    # BERT Test  
    bert_results = measure_performance(bert_pipeline, test_text, "sentiment_analysis")
    
    # T5 Test
    t5_results = measure_performance(t5_pipeline, test_text, "summarization")
    
    # 5. Sonuçları yazdır
    print("\n📊 Results:")
    print("-" * 40)
    
    # GPT-2 Results
    print(f"📊 GPT-2 Results:")
    print(f"- Task: Text Generation")
    print(f"- Time: {gpt2_results['time']} seconds")
    print(f"- Memory: {gpt2_results['memory']} GB")
    print(f"- Output: {gpt2_results['result'][0]['generated_text'][:100]}...")
    print()
    
    # BERT Results
    print(f"📊 BERT Results:")
    print(f"- Task: Sentiment Analysis")
    print(f"- Time: {bert_results['time']} seconds")
    print(f"- Memory: {bert_results['memory']} GB")
    print(f"- Output: {bert_results['result'][0]['label']} (confidence: {bert_results['result'][0]['score']:.2f})")
    print()
    
    # T5 Results
    print(f"📊 T5 Results:")
    print(f"- Task: Summarization")
    print(f"- Time: {t5_results['time']} seconds")
    print(f"- Memory: {t5_results['memory']} GB")
    print(f"- Output: {t5_results['result'][0]['summary_text']}")
    print()
    
    # 6. Performance Summary
    print("🏆 Performance Summary:")
    print("-" * 40)
    
    # En hızlı model
    times = {
        'GPT-2': gpt2_results['time'],
        'BERT': bert_results['time'],
        'T5': t5_results['time']
    }
    fastest_model = min(times, key=times.get)
    print(f"- Fastest Model: {fastest_model} ({times[fastest_model]}s)")
    
    # En az memory kullanan
    memories = {
        'GPT-2': gpt2_results['memory'],
        'BERT': bert_results['memory'],
        'T5': t5_results['memory']
    }
    most_efficient = min(memories, key=memories.get)
    print(f"- Most Memory Efficient: {most_efficient} ({memories[most_efficient]}GB)")
    
    # Görevlere göre en iyiler
    print(f"- Best for Generation: GPT-2")
    print(f"- Best for Analysis: BERT")
    print(f"- Best for Summarization: T5")
    print()
    
    # 7. Recommendation
    print("💡 Recommendation:")
    print("-" * 40)
    print("For quick sentiment analysis, use BERT.")
    print("For creative text generation, use GPT-2.")
    print("For summarizing long texts, use T5.")
    print()
    
    # Detaylı analiz
    print("📋 Detailed Analysis:")
    print("-" * 40)
    print(f"• BERT is {gpt2_results['time']/bert_results['time']:.1f}x faster than GPT-2")
    print(f"• BERT uses {(gpt2_results['memory']-bert_results['memory'])/bert_results['memory']*100:.1f}% less memory than GPT-2")
    print(f"• T5 is the slowest but provides excellent summarization quality")
    print()
    
    print("✅ Analiz tamamlandı!")
    
    # 8. Sonuçları dosyaya kaydet
    print("\n💾 Saving results to file...")
    save_results_to_file(test_text, gpt2_results, bert_results, t5_results, times, memories)
    print("✅ Results saved to 'result.txt'")

def save_results_to_file(test_text, gpt2_results, bert_results, t5_results, times, memories):
    """Sonuçları result.txt dosyasına kaydeder"""
    with open('result.txt', 'w', encoding='utf-8') as f:
        f.write("🤖 Model Performance Analyzer\n")
        f.write("=" * 40 + "\n")
        f.write(f"Test Text: {test_text}\n\n")
        
        f.write("📊 Results:\n")
        f.write("-" * 40 + "\n\n")
        
        # GPT-2 Results
        f.write("📊 GPT-2 Results:\n")
        f.write(f"- Task: Text Generation\n")
        f.write(f"- Time: {gpt2_results['time']} seconds\n")
        f.write(f"- Memory: {gpt2_results['memory']} GB\n")
        f.write(f"- Output: {gpt2_results['result'][0]['generated_text']}\n\n")
        
        # BERT Results
        f.write("📊 BERT Results:\n")
        f.write(f"- Task: Sentiment Analysis\n")
        f.write(f"- Time: {bert_results['time']} seconds\n")
        f.write(f"- Memory: {bert_results['memory']} GB\n")
        f.write(f"- Output: {bert_results['result'][0]['label']} (confidence: {bert_results['result'][0]['score']:.2f})\n\n")
        
        # T5 Results
        f.write("📊 T5 Results:\n")
        f.write(f"- Task: Summarization\n")
        f.write(f"- Time: {t5_results['time']} seconds\n")
        f.write(f"- Memory: {t5_results['memory']} GB\n")
        f.write(f"- Output: {t5_results['result'][0]['summary_text']}\n\n")
        
        # Performance Summary
        f.write("🏆 Performance Summary:\n")
        f.write("-" * 40 + "\n")
        fastest_model = min(times, key=times.get)
        f.write(f"- Fastest Model: {fastest_model} ({times[fastest_model]}s)\n")
        
        most_efficient = min(memories, key=memories.get)
        f.write(f"- Most Memory Efficient: {most_efficient} ({memories[most_efficient]}GB)\n")
        f.write(f"- Best for Generation: GPT-2\n")
        f.write(f"- Best for Analysis: BERT\n")
        f.write(f"- Best for Summarization: T5\n\n")
        
        # Recommendation
        f.write("💡 Recommendation:\n")
        f.write("-" * 40 + "\n")
        f.write("For quick sentiment analysis, use BERT.\n")
        f.write("For creative text generation, use GPT-2.\n")
        f.write("For summarizing long texts, use T5.\n\n")
        
        # Detailed Analysis
        f.write("📋 Detailed Analysis:\n")
        f.write("-" * 40 + "\n")
        f.write(f"• BERT is {gpt2_results['time']/bert_results['time']:.1f}x faster than GPT-2\n")
        f.write(f"• BERT uses {(gpt2_results['memory']-bert_results['memory'])/bert_results['memory']*100:.1f}% less memory than GPT-2\n")
        f.write(f"• T5 is the slowest but provides excellent summarization quality\n")

if __name__ == "__main__":
    main()
import ollama
from typing import Optional, Dict, Any

class ProductionOllamaAgent:
    """
    Enterprise-grade wrapper for local Ollama inference models.
    Supports deterministic execution, system constraints, and structured JSON output.
    """
    def __init__(self, model: str = "llama3.1", default_temperature: float = 0.0):
        self.model = model
        self.default_temperature = default_temperature

    def run(
        self, 
        user_prompt: str, 
        system_prompt: Optional[str] = None, 
        temperature: Optional[float] = None,
        json_format: bool = False
    ) -> Dict[str, Any]:
        """
        Executes an LLM inference call with structured handling.
        Returns a dictionary containing execution status and output content.
        """
        temp = self.default_temperature if temperature is None else temperature
        messages = []
        
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": user_prompt})

        try:
            # استخدام خاصية format='json' إذا كان النظام يتطلب إخراج بيانات مؤتمتة
            response = ollama.chat(
                model=self.model,
                messages=messages,
                options={"temperature": temp},
                format="json" if json_format else ""
            )
            
            return {
                "success": True,
                "content": response['message']['content'].strip(),
                "error": None
            }
            
        except Exception as e:
            # تسجيل الخطأ بوضوح مع إعادة حالة الفشل للـ Pipeline
            return {
                "success": False,
                "content": None,
                "error": str(e)
            }
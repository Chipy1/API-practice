import os
import json
import time
from dotenv import load_dotenv
from openai import OpenAI
from openai import _exceptions


# Load environment.
load_dotenv()
api_key = os.getenv('LLM_API_KEY')
api_endpoint = os.getenv('LLM_API_ENDPOINT')
api_llm_model = os.getenv('LLM_MODEL')
client = OpenAI(api_key=api_key, base_url=api_endpoint)

# Debug.
print(f'API key loaded: {api_key[:5] if api_key else "Not found"}...')



# Functions go here.

def parse_resume(text: str) -> dict | None:
    """Extracts structurized data from resume's text:
    name,
    experience_years,
    skills,
    target_position,
    salary_from,
    work_format."""
    system_prompt = """
        You are an HR assistant. Extract data from resume and return strictly in JSON format.

        Schema:
        {
            "name": string,
            "experience_years": number,
            "skills": [string],
            "target_position": string,
            "salary_from": number or null,
            "work_format": string
        }

        IMPORTANT:
        work_format MUST be exactly one of:
        - "remote"
        - "office"
        - "hybrid"

        If the work format cannot be determined, return null.
        Do not invent or use other values.
        """
    try:
        response = client.chat.completions.create(
            model=api_llm_model,
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': f'Parse resume:\n{text}'}
            ],
            response_format={'type': 'json_object'}
        )
        return json.loads(response.choices[0].message.content)
    except _exceptions.RateLimitError as e:
        print(f'Request rate limit hit. Waiting 10s... ({e})')
        time.sleep(10)
        return None
    except Exception as e:
        print(f'Error: {e}')
        return None

def concurrent_parse_resumes(resumes) -> dict | None:
    from concurrent.futures import ThreadPoolExecutor, as_completed

    results = [None] * len(resumes)

    with ThreadPoolExecutor(max_workers=10) as executor:
        # Запускаем обработку всех резюме
        futures = {
            executor.submit(parse_resume, resume): i
            for i, resume in enumerate(resumes)
        }

        # Забираем результаты по мере завершения запросов
        for completed, future in enumerate(as_completed(futures), 1):
            i = futures[future]

            try:
                parsed = future.result()
                results[i] = parsed
            except Exception as e:
                print(f'Error parsing resume {i + 1}: {e}')

            print(f'Ready {completed}/{len(resumes)}')

    # Убираем неудачно обработанные резюме
    results = [r for r in results if r is not None]
    
    print(f'\nParsed: {len(results)} of {len(resumes)} resumes')
    print()
    
    return results
    
def match_candidates(vacancy: dict, candidates: list) -> list:
    """
    Подбирает кандидатов из списка по совпадению навыков.

    Args:
        vacancy: Разобранная вакансия (результат parse_vacancy)
        candidates: Список разобранных резюме (результаты parse_resume)

    Returns:
        Список подходящих кандидатов с указанием совпавших навыков
    """
    # TODO: Реализуйте функцию
    # Подсказки:
    # 1. Возьмите required_skills из vacancy
    # 2. Для каждого кандидата найдите пересечение его skills с required_skills
    # 3. Верните кандидатов, у которых совпало >= 2 навыков
    # 4. В возвращаемый словарь добавьте поле matched_skills

    pass

def parse_vacancy(text: str) -> dict | None:
    """
    Извлекает структурированные данные из текста вакансии.

    Args:
        text: Текст вакансии в произвольном формате

    Returns:
        Словарь с полями position, company, required_skills,
        nice_to_have, experience_required, salary_to, work_format
        или None при ошибке
    """
    # TODO: Реализуйте функцию
    # Подсказки:
    # 1. Системный промпт: опишите роль и схему JSON
    # 2. Не забудьте слово JSON в системном промпте!
    # 3. Передайте text в user-сообщение
    # 4. Используйте response_format={'type': 'json_object'}
    # 5. Верните json.loads(response.choices[0].message.content)

    

    system_prompt = """
        You are an HR assistant. Extract data from vacancy  and return strictly in JSON format.

        Schema:
        {
            "name": string,
            "experience_years": number,
            "skills": [string],
            "target_position": string,
            "salary_from": number or null,
            "work_format": string
        }

        IMPORTANT:
        work_format MUST be exactly one of:
        - "remote"
        - "office"
        - "hybrid"

        If the work format cannot be determined, return null.
        Do not invent or use other values.
        """
    try:
        response = client.chat.completions.create(
            model=api_llm_model,
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': f'Parse resume:\n{text}'}
            ],
            response_format={'type': 'json_object'}
        )
        return json.loads(response.choices[0].message.content)
    except _exceptions.RateLimitError as e:
        print(f'Request rate limit hit. Waiting 10s... ({e})')
        time.sleep(10)
        return None
    except Exception as e:
        print(f'Error: {e}')
        return None

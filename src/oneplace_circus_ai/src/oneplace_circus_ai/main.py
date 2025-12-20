#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from oneplace_circus_ai.crew import OneplaceCircusAi

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")



def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': '''
        W Boże Ciało Buc postanowił skorzystać z mobilnej wersji Oneplace.
        Problem polegał na tym, że aplikacja nie działała — a Buc zdążył już osiągnąć około 1,5 promila.
        
        Po kilku nieudanych próbach „kliknięcia w to coś na tym małym ekranie” Buc zawiadomił Herflika.
        Rozmowa była krótka, chaotyczna i pełna dygresji o rybach, ale przekaz był jasny: „TO MA DZIAŁAĆ. TERAZ.”
        
        Herflik, bez chwili refleksji, bardzo brutalnie przekazał informację Adrianowi, jasno dając do zrozumienia, że:
        
        aplikacja musi zostać natychmiast naprawiona,
        
        brak działania w dzień wolny nie jest żadnym argumentem,
        
        a ewentualne konsekwencje „zostaną omówione twarzą w twarz”.
        
        Problem w tym, że Adrian nie miał przy sobie komputera.
        
        Rozpoczął się wyścig z czasem.
        W miarę upływu minut proporcjonalnie rosło stężenie alkoholu we krwi Buca oraz jego poziom frustracji.
        Telefony do Herflika stawały się coraz częstsze, coraz mniej zrozumiałe i coraz bardziej agresywne — każdy z nich sprowadzał się do jednego pytania:
        
        „No i co? Działa już czy jeszcze nie?”
        
        ''',
        'date': datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    }

    try:
        OneplaceCircusAi().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        OneplaceCircusAi().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        OneplaceCircusAi().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        OneplaceCircusAi().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = OneplaceCircusAi().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")

from ddgs import DDGS

def ask_llm(question):

    q = question.lower()

    # smart agriculture responses
    if "rice growth" in q:
        return """
        To increase rice growth:
        
        • Use balanced NPK fertilizers
        • Maintain proper irrigation
        • Remove weeds regularly
        • Use quality rice seeds
        • Monitor pests and diseases
        """

    elif "fertilizer" in q:
        return """
        Recommended fertilizers:
        
        • Urea (Nitrogen)
        • DAP fertilizer
        • Organic compost
        """

    else:

        query = f"{question} agriculture farming"

        with DDGS() as ddgs:

            results = list(ddgs.text(query, max_results=3))

            if results:
                return results[0]["body"]

        return "No agriculture information found."
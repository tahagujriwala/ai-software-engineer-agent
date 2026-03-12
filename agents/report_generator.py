from app.logger import logger

def report_generator_agent(state):
    logger.info("Running Report Generator Agent")

    report = f"""
    CODE SUMMARY
    {state['code_summary']}

    BUGS FOUND
    {state['bugs']}

    SUGGESTED FIXES
    {state['fixes']}

    GENERATED TESTS
    {state['tests']}
    """

    return {"report": report}
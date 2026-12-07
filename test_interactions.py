from common import *
with browser() as page:
    for route in ['right','both','behind']:
        change(page,'route',route); assert page.locator('#route').input_value()==route; click(page,'windowReset'); page.wait_for_timeout(150)
    for event in ['child','family','lamb','sheep','star']:
        change(page,'interactionSelection',event); assert page.locator('#interactionSelection').input_value()==event
        click(page,'startTestEvent'); page.wait_for_timeout(250); click(page,'stopTestEvent')
        assert page.locator('#interactionFeedback').evaluate('(e)=>e.hidden')
    for id in ['startTestMeteor','startWindGust','startDustDevil']: click(page,id)
    page.wait_for_timeout(500)
print('Route and event controls exercised without browser errors')

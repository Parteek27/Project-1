class BrowserUtils:
    def __init__(self,driver):
        self.driver = driver
    # this class below is a common action that can be used across multiple class under POM (page object model)
    # this can be used for any action that is getting repeated across multiple POMs
    # it is uses parent to child class (object orient lectures)
        # however, we would have to activate driver in this browserutils also to make sure it works
        # to do so, we have to declare driver from child class to parent using:         super().__init__(driver)
    def getTitle(self):
        return self.driver.title
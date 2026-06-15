import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
driver = None

# pytest -n 4 -m smoke --browser_name firefox --html=reports/reports.html

# we have to register the options that we are defining to be executed from the cmd line
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        help="browser selection",
    )

@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("--browser_name")
    if browser_name == "chrome": # we should declare browser_name GLOBALLY
        # this is needed to allow passing the details in the run cmd line directly so that it can be changed as per the run
        # instead of manually making changes to each script and commiting every time
        # we can pass the driver name in the cmd line: --browser_name firefox or --browser_name chrome
            # and all the tests will be executed in the requested driver
        chrome_options = ChromeOptions()
        chrome_options.add_experimental_option("prefs", {
            "profile.password_manager_leak_detection": False,
            "credentials_enable_service": False,
            "password_manager_enabled": False
        })
        driver = webdriver.Chrome(options=chrome_options)
        driver.implicitly_wait(4)
    elif browser_name == "edge":
        edge_options = EdgeOptions()
        # Edge is built on Chromium, so it uses the exact same dictionary structure
        edge_options.add_experimental_option("prefs", {
            "profile.password_manager_leak_detection": False,
            "credentials_enable_service": False,
            "password_manager_enabled": False
        })
        driver = webdriver.Edge(options=edge_options)
    elif browser_name == "firefox":
        firefox_options = FirefoxOptions()
        # Firefox relies on internal profile configuration preferences
        firefox_options.set_preference("signon.rememberSignons", False)
        firefox_options.set_preference("security.insecure_password.ui.enabled", False)
        driver = webdriver.Firefox(options=firefox_options)
    else:
        raise ValueError(f"Browser type '{browser_name}' is not supported by this automation hub.")
    driver.implicitly_wait(4)
    driver.maximize_window()
    if request.cls is not None:
        request.cls.driver = driver

    yield driver # before test function execution
    driver.close() # after test function execution

'''@pytest.hookimpl( hookwrapper=True )
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
        :param item:
        """
    pytest_html = item.config.pluginmanager.getplugin( 'html' )
    outcome = yield
    report = outcome.get_result()
    extra = getattr( report, 'extra', [] )

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr( report, 'wasxfail' )
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join (os.path.dirname( __file__ ), 'reports')
            file_name = os.path.join (reports_dir, report.nodeid.replace( "::", "_" ) + ".png")
            print( "file name is " + file_name )
            _capture_screenshot( file_name )
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append( pytest_html.extras.html( html ) )
        report.extras = extra

def _capture_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)'''


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
    Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
    :param item:
    """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    # Wrap the entire reporting evaluation block to prevent Python 3.14 Jenkins crashes
    try:
        if report.when == 'call' or report.when == "setup":
            xfail = hasattr(report, 'wasxfail')
            if (report.skipped and xfail) or (report.failed and not xfail):
                reports_dir = os.path.join(os.path.dirname(__file__), 'reports')

                # Ensure the target report output directory exists dynamically
                if not os.path.exists(reports_dir):
                    os.makedirs(reports_dir)

                # Format file paths safely across cross-platform OS processes
                safe_node_id = report.nodeid.replace("::", "_").replace("/", "_").replace("\\", "_")
                file_name = os.path.join(reports_dir, safe_node_id + ".png")
                print("file name is " + file_name)

                # Safely execute screenshot capture logic
                _capture_screenshot(file_name)

                if os.path.exists(file_name):
                    html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                           'onclick="window.open(this.src)" align="right"/></div>' % file_name
                    extra.append(pytest_html.extras.html(html))

        report.extras = extra

    except Exception as e:
        # Gracefully log any underlying environment errors without blowing up the test execution framework
        print(f"Jenkins-Safety-Catch: Screenshot hook bypassed an issue: {e}")


def _capture_screenshot(file_name):
    try:
        # Global driver instances can drop references inside background Jenkins loops
        if 'driver' in globals() or 'driver' in locals():
            driver.get_screenshot_as_file(file_name)
        else:
            print("Jenkins-Safety-Catch: WebDriver reference is missing or unavailable.")
    except Exception as capture_error:
        print(f"Jenkins-Safety-Catch: Failed to save browser image binary data: {capture_error}")

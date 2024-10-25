# import streamlit as st
# import streamlit.components.v1 as components

# def run_google_analytics():
#     print("Running Google Analytics")
#     # with open("./routes/component/google_analytics.html", "r") as f:
#     #     html_code = f.read()
#     #     components.html(html_code, height=0)


from bs4 import BeautifulSoup
import shutil
import pathlib
import logging
import streamlit as st


def run_google_analytics():
    # replace G-XXXXXXXXXX to your web app's ID
    
    analytics_js = """
    <!-- Global site tag (gtag.js) - Google Analytics -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-DMVLV127WM"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag(){dataLayer.push(arguments);}
        gtag('js', new Date());
        gtag('config', 'G-DMVLV127WM');


        // custom function
        function helloworld() {

            console.log('Hello, World!');
        }

    </script>
    <div id="G-DMVLV127WM"></div>

    """
    analytics_id = "G-DMVLV127WM"

    
    # Identify html path of streamlit
    index_path = pathlib.Path(st.__file__).parent / "static" / "index.html"
    #print(index_path)
    logging.info(f'editing {index_path}')
    soup = BeautifulSoup(index_path.read_text(), features="html.parser")
    if not soup.find(id=analytics_id): # if id not found within html file
        bck_index = index_path.with_suffix('.bck')
        if bck_index.exists():
            shutil.copy(bck_index, index_path)  # backup recovery
        else:
            shutil.copy(index_path, bck_index)  # save backup
        html = str(soup)
        new_html = html.replace('<head>', '<head>\n' + analytics_js) 
        index_path.write_text(new_html) # insert analytics tag at top of head

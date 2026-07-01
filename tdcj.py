import io
import scrapy
from pypdf import PdfReader

class TdcjSpider(scrapy.Spider):
    name = "tdcj"
    start_urls = ["https://info.publicintelligence.net/thegangdictionary.pdf"]

    custom_settings = {
    "USER_AGENT": "Mozilla/5.0 (compatible; research-bot/1.0)"
    }
    
    def parse(self, response):
        
        pdf_stream = io.BytesIO(response.body)
        reader = PdfReader(pdf_stream, strict=False)

        extracted_text = ""
        for index, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                extracted_text += f"\n--- Page {index + 1} ---\n{page_text}"

        yield {"url": response.url, "text": extracted_text}
import re

from playwright.sync_api import Playwright,Page
class storeOnstovePage:
    def __init__(self, page:Page):
        self.page = page
        #===================Case 2.1================
        self.restrict_url= "https://store.onstove.com/en/restrictions/agree?productNo=2173"
        self.age_warning_message = page.get_by_text("Some of the content in this game is not suitable for players under the age of 18. Do you still wish to view the page?")
        self.continue_btn= page.get_by_role("button",name="Continue")
        self.action_taimanin_title= page.locator("//h2[text()='Action Taimanin']")
        #======================Case 3=============================
        self.store_stove_url="https://store.onstove.com/en"
        self.search_box1=page.locator("#customGNBArea > div.str-gnb > div > div > div > div.max-xs\\:max-w-auto.max-xs\\:px-20.mx-auto.max-w-\\[138\\.0rem\\].px-40.relative.z-\\[90\\] > div > div.uid_store_gnb_search_container.max-sm\\:flex-1.relative.w-\\[21\\.0rem\\].shrink-0.rounded-full.z-\\[10\\].only-md\\:w-\\[6\\.4rem\\].only-md\\:pr-\\[3\\.0rem\\] > div > div.flex-1.overflow-hidden.relative.z-\\[3\\] > div > button")
        self.search_box2=page.get_by_placeholder("Search").nth(0)
        self.LordNine_game=page.locator("//span[contains(@class,'truncate') and contains(.,'Lord Nine')]")
        #========================Case4===================
        self.baseGame_btn=page.locator("//span[contains(text(),'Base Game')]")
        self.nineTeen_btn=page.locator("//span[contains(text(),'19+')]")
        self.searchResult_count=page.locator("//em[@class='text-md leading-lg text-on-surface-elevation-1']")
        self.searchResult_item=page.locator("div.w-full.flex-1 ul.flex-col > li")
        self.page_buttons = self.page.locator("//span/button[contains(@class,'inline-block h-32 min-w-32 rounded-[1.6rem]')]")
        #============================Case 5===============================
        self.gridView_btn=page.get_by_role("button",name="카드형")
        self.pulseOfLove_game= page.locator('a[href="/en/games/3628"]')
        self.heartIcon=page.locator("//button/i[contains(@class,'stove-ui-icon h-20 w-20 text-3xl before:ic-v2-community-like-fill')]").first
        self.cardIcon=page.locator("//button/i[contains(@class,'stove-ui-icon h-20 w-20 text-3xl before:ic-v2-navigation-cart-fill')]").first
        self.pulseOfLove_title=page.locator("//p[contains(@class,'inds-product-card-hover-title') and contains(text(),'Pulse of Love')]")



    def click_action(self,field: str):
        actions = {
            "restrictions_url": lambda: self.page.goto(self.restrict_url),
            "continue": lambda: self.continue_btn.click(),
            "refresh": lambda: self.page.reload(),
            "store_onstove_url": lambda: self.page.goto(self.store_stove_url),
            "Base Game": lambda: self.baseGame_btn.click(),
            "+19": lambda: self.nineTeen_btn.click(),
            "Grid view": lambda: self.gridView_btn.click(),



        }
        action = actions.get(field)
        if action is None:
            raise ValueError(f"Field '{field}' not found in field_map")
        action()


    def get_locator(self, field: str):
        field_locator_map = {
            "age warning message":  self.age_warning_message,
            "game Action Taimanin": self.action_taimanin_title,
            "Lord Nine":  self.LordNine_game,
            "heart icon":  self.heartIcon,
            "cart icon":  self.cardIcon,
            "Pulse of Love":  self.pulseOfLove_title,
        }
        locator_func = field_locator_map.get(field)
        if locator_func is None:
            raise ValueError(f"Field '{field}' not found in field_map")
        return locator_func

    def fill_search_action(self, field: str):
        self.search_box1.click(force=True)
        self.search_box2.fill(field, timeout=10000)
    def assert_search_result_count(self,page:Page):
        self.page.wait_for_load_state("networkidle")
        self.result_count = self.searchResult_count.inner_text()
        self.total_number = int(re.search(r'\d+',self.result_count).group())
        self.total_pages = self.page_buttons.count()
        print (f"total_page{self.total_pages}")
        total_items = 0
        for i in range(self.total_pages):
            count =self.searchResult_item.count()
            total_items+= self.searchResult_item.count()
            print(f"Page {i + 1}: {count} items | tổng: {total_items}")
            if i < self.total_pages -1:
                first_item_before = self.searchResult_item.first.inner_text()
                self.page_buttons.nth(i + 1).click()
                self.page.wait_for_load_state("networkidle")
                self.page.wait_for_function(
                    """(oldText) => {
                        const first = document.querySelector('ul.flex.flex-col li:first-child');
                        return first && first.innerText !== oldText;
                    }""",
                    arg=first_item_before,
                    timeout=10000
                )
        assert(self.total_number == total_items),\
        f"faile :expectation {self.total_number},actual {total_items}"




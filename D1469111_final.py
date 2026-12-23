"""
數位行銷程式設計基礎 Python 期末考
上機實作：廣告成效分析與投放建議
"""

# ==========================================
# 原始資料與門檻設定
# ==========================================
ads_original = [
    {"campaign": " A Search ", "impressions": 1000, "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B Social", "impressions": 2000, "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C Video", "impressions": 0, "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D Email", "impressions": 500, "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E Retarget", "impressions": 1000, "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F Event", "impressions": 1000, "clicks": 0, "cost": 0, "orders": 0},
]

# ==========================================
# 二、需定義的兩個函式
# ==========================================

def calc_metrics(impressions, clicks, cost, orders):
    """
    計算 CTR 與 CPA
    - CTR = clicks / impressions (當 impressions 為 0 時為 None；當 clicks 為 0 時為 0.0)
    - CPA = cost / orders (當 orders 為 0 時為 None)
    """
    # 計算 CTR
    if impressions == 0:
        ctr = None
    else:
        ctr = clicks / impressions

    # 計算 CPA
    if orders == 0:
        cpa = None
    else:
        cpa = cost / orders

    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    """
    依據處理規則判斷投放建議：
    ① 曝光為 0 -> 「尚無曝光」
    ② CTR >= CTR_MIN 且 CPA 非 None 且 CPA <= CPA_LIMIT -> 「加碼」
    ③ 其餘 CTR >= CTR_MIN -> 「觀察轉換」
    ④ 其餘 -> 「換素材」
    """
    if impressions == 0:
        return "尚無曝光"
    
    if ctr is not None and ctr >= ctr_min:
        if cpa is not None and cpa <= cpa_limit:
            return "加碼"
        else:
            return "觀察轉換"
    
    return "換素材"


# ==========================================
# 測試與輸出處理流程
# ==========================================

def run_test(test_name, ads_data, ctr_min=0.03, cpa_limit=100):
    print("=" * 60)
    print(f"【{test_name}】(CTR_MIN={ctr_min}, CPA_LIMIT={cpa_limit})")
    print("=" * 60)
    
    # 統計變數初始化
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0
    
    counts = {"尚無曝光": 0, "加碼": 0, "觀察轉換": 0, "換素材": 0}
    boost_list = []
    
    # 逐筆處理廣告資料
    for ad in ads_data:
        # 1. 廣告名稱處理 (去除頭尾空白並轉小寫，不改動原資料)
        cleaned_name = ad["campaign"].strip().lower()
        
        # 2~3. 計算指標
        ctr, cpa = calc_metrics(ad["impressions"], ad["clicks"], ad["cost"], ad["orders"])
        
        # 4. 投放建議
        recommendation = decide(ad["impressions"], ctr, cpa, ctr_min, cpa_limit)
        
        # 5. 統計與加碼名單
        counts[recommendation] += 1
        if recommendation == "加碼":
            boost_list.append(cleaned_name)
            
        # 累加總數
        total_impressions += ad["impressions"]
        total_clicks += ad["clicks"]
        total_cost += ad["cost"]
        total_orders += ad["orders"]
        
        # 格式化輸出
        ctr_str = f"{ctr * 100:.2f}%" if ctr is not None else "NA"
        cpa_str = f"{cpa:.2f}" if cpa is not None else "NA"
        print(f"{cleaned_name} CTR={ctr_str} CPA={cpa_str} 建議={recommendation}")
    
    # 6. 計算整體指標 (使用總資料計算，不先四捨五入)
    overall_ctr = (total_clicks / total_impressions) if total_impressions > 0 else None
    overall_cpa = (total_cost / total_orders) if total_orders > 0 else None
    
    overall_ctr_str = f"{overall_ctr * 100:.2f}%" if overall_ctr is not None else "NA"
    overall_cpa_str = f"{overall_cpa:.2f}" if overall_cpa is not None else "NA"
    
    # 輸出摘要
    print("\n[摘要項目]")
    print(f"廣告數與分類筆數: 本次廣告數={len(ads_data)} 支 (尚無曝光: {counts['尚無曝光']}支, 加碼: {counts['加碼']}支, 觀察轉換: {counts['觀察轉換']}支, 換素材: {counts['換素材']}支)")
    print(f"加碼名單: {boost_list}")
    print(f"四項總數: 總曝光={total_impressions}, 總點擊={total_clicks}, 總花費={total_cost}, 總訂單={total_orders}")
    print(f"整體指標: 整體 CTR={overall_ctr_str}, 整體 CPA={overall_cpa_str}")
    print("\n")


# ==========================================
# 執行四組必要測試
# ==========================================

# 測試一：完整 ads, CTR_MIN=0.03, CPA_LIMIT=100
run_test("測試一：完整 ads (基本門檻)", ads_original, ctr_min=0.03, cpa_limit=100)

# 測試二：完整 ads, CTR_MIN=0.04, CPA_LIMIT=100
run_test("測試二：完整 ads (CTR_MIN 提高至 0.04)", ads_original, ctr_min=0.04, cpa_limit=100)

# 測試三：[ads[2]] (僅零曝光廣告)
test3_data = [ads_original[2]]
run_test("測試三：僅零曝光廣告 [ads[2]]", test3_data, ctr_min=0.03, cpa_limit=100)

# 測試四：[] (無廣告資料)
test4_data = []
run_test("測試四：沒有廣告資料 []", test4_data, ctr_min=0.03, cpa_limit=100)


# ==========================================
# 短說明回答
# ==========================================
print("=" * 60)
print("【短說明】")
print("=" * 60)
print("(1) 零訂單的 CPA 為什麼不是 0？")
print("    答：CPA (Cost Per Action/Order) 代表「獲得每筆訂單的平均花費」，公式為：總花費 / 總訂單數。")
print("        當訂單數為 0 時，分母為 0。在數學上「除以 0」是無定義的（Undefined），無法計算出數值，")
print("        因此 CPA 應為 None (NA)，而非 0（若為 0 會誤導成獲客成本為 0 元）。")
print("\n(2) 測試二有哪些廣告的建議改變？請指出原建議、新建議及原因：")
print("    答：改變的廣告為：")
print("        • a_search：原建議為「加碼」 (CTR=3.00% >= 0.03, CPA=100.00 <= 100)；")
print("                   新建議為「換素材」。原因：提高門檻後，CTR=3.00% < 0.04 (未達 CTR_MIN)，直接判定為換素材。")
print("        • e_retarget：原建議為「觀察轉換」 (CTR=4.00% >= 0.03, CPA=150.00 > 100)；")
print("                     新建議為「觀察轉換」。原因：CTR=4.00% 剛好等於新門檻 0.04 (符合 CTR >= CTR_MIN)，但 CPA=150 > 100，仍維持觀察轉換。")
print("        結論：只有 a_search 從「加碼」變成「換素材」。因為其 CTR (3.00%) 低於新門檻 0.04。")

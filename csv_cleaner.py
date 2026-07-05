import csv
from datetime import datetime

KEYS = ["name", "date", "amount"]

def check_name(name):
    reasons = []
    cleaned = name.strip()
    if cleaned == "":
        reasons.append({"field": "name", "error": "empty"})
        return reasons
    if name != cleaned:
        reasons.append({"field": "name", "error": "whitespace"})
    return reasons

def check_date(date):
    reasons = []
    cleaned = date.strip()
    if cleaned == "":
        reasons.append({"field": "date", "error": "empty"})
        return reasons
    if date != cleaned:
        reasons.append({"field": "date", "error": "whitespace"})
    try:
        datetime.strptime(cleaned, "%Y-%m-%d")
    except ValueError:
        reasons.append({"field": "date", "error": "bad_format"})
    return reasons

def check_amount(amount):
    reasons = []
    cleaned = amount.strip()
    if cleaned == "":
        reasons.append({"field": "amount", "error": "empty"})
        return reasons
    if amount != cleaned:
        reasons.append({"field": "amount", "error": "whitespace"})
    try: 
        cleaned = float(cleaned)
    except ValueError:
        reasons.append({"field": "amount", "error": "not_a_number"})
        return reasons
    if  cleaned < 0:
        reasons.append({"field": "amount", "error": "not_positive"})
    if cleaned % 1 != 0:
        reasons.append({"field": "amount", "error": "not_integer"})
    return reasons

def check_row(row):
    reasons = []
    reasons += check_name(row["name"])
    reasons += check_date(row["date"])
    reasons += check_amount(row["amount"])
    return reasons

def load_from_file(data_name):
    result = []
    fieldnames = None
    try:
        with open(data_name, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames
            result = list(reader)
    except FileNotFoundError:
        result = False
    return result, fieldnames
        
def check_structure(fieldnames):
    reasons = []
    for key in KEYS:
        if key not in fieldnames:
            reasons.append(key)
    return reasons

def process_file(data_name):
    error = None
    correct_rows = []
    incorrect_rows = []
    result, fieldnames = load_from_file(data_name)
    if result is False:
        error = "data_not_found"
        return error, correct_rows, incorrect_rows
    elif result == []:
        error = "empty_data"
        return error, correct_rows, incorrect_rows
    reasons = check_structure(fieldnames)
    if reasons != []:
        error = "structure_error"
        return error, correct_rows, incorrect_rows
    for row in result:
        reasons = check_row(row)
        if reasons == []:
            correct_rows.append(row)
        else:
            incorrect_rows.append({"row":row, "reasons":reasons})
    return error, correct_rows, incorrect_rows

def main():
    print("程式啟動，若要關閉，請在輸入檢測檔案名稱階段輸入q")
    print()
    while True:
        data_name = input("輸入想檢測的檔案名稱:（範例：data.csv）")
        print()
        if data_name.lower() == "q":
            print("程式即將關閉，感謝本次使用")
            break
        error, correct_rows, incorrect_rows = process_file(data_name)
        if error == "data_not_found":
            print("讀檔失敗，並未讀取到對應名稱的檔案，請檢查輸入內容並重新嘗試")
            continue
        elif error == "empty_data":
            print("對應名稱的檔案中並未讀取到任何內容")
            continue
        elif error == "structure_error":
            print("對應名稱的檔案格式與本程式欲檢測的目標不符")
            continue
        else:
            print(f"檢測完畢，正確的資料一共有{len(correct_rows)}條，錯誤的資料一共有{len(incorrect_rows)}條")
            print("以下為錯誤資料及對應錯誤原因，請檢視")
            print()
            num = 0
            for incorrect_row in incorrect_rows:
                num = num + 1
                print(f"第{num}條:{incorrect_row['row']}")
                for reason in incorrect_row["reasons"]:
                    if reason["field"] == "name":
                        if reason["error"] == "empty":
                            print("商品名稱:未輸入")
                        elif reason["error"] =="whitespace":
                            print("商品名稱:存在空格")
                    if reason["field"] == "date":
                        if reason["error"] == "empty":
                            print("日期:未輸入")
                        elif reason["error"] == "whitespace":
                            print("日期:存在空格")
                        if reason["error"] == "bad_format":
                            print("日期:格式錯誤(範例:2026-06-30)")
                    if reason["field"] == "amount":
                        if reason["error"] == "empty":
                            print("金額:未輸入")
                        elif reason["error"] == "whitespace":
                            print("金額:存在空格")
                        if reason["error"] == "not_a_number":
                            print("金額:並非數字")
                        if reason["error"] == "not_positive":
                            print("金額:不是正數")
                        if reason["error"] == "not_integer":
                            print("金額:不是整數")
                print()
                
main()
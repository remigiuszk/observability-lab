def main():
    codes = [200, 201, 404, 500, 200, 503, 401, 404, 500, 502, 204, 403, 503, 200]
    result1 = [code for code in codes if 400 <= code < 500]
    print(result1)

    unique_codes = {code for code in codes if 500 <= code < 600}
    print(unique_codes)

    dictionary = {code: "OK" if code < 400 else "ERROR" for code in codes}
    print(dictionary)

    dictionary2 = {code: f"{code // 100}xx" for code in codes}
    print(dictionary2)

if __name__ == "__main__":
    main()
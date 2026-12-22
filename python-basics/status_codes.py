def count_occurences(codes):
    result = {}
    for c in codes:
        if c not in result.keys():
            result[c] = 1
        else:
            result[c] = result[c] + 1
    return result

def count_error_rate(codes):
    if len(codes) == 0:
        return 0
    errors = filter(filter_fun, codes);
    return (len(list(errors)) / len(codes) * 100);

def filter_fun(x):
    return 500 <= x < 600

def main():
    codes = [200, 200, 404, 500, 200, 503, 201, 404, 200, 502]
    counts = count_occurences(codes)
    for code, count in counts.items():
        print(f"{code}: {count}")

    print(f"Error rate(5xx): {count_error_rate(codes):.1f}%")

if __name__ == "__main__":
    main()
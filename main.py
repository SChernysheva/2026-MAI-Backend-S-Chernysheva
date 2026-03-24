from cache import LRUCache


def main():
    cache = LRUCache(100)
    cache.set('Jesse', 'Pinkman')
    cache.set('Walter', 'White')
    cache.set('Jesse', 'James')

    result = cache.get('Jesse')
    print(f"cache.get('Jesse') = {result}") #James

    cache.rem('Walter')
    result = cache.get('Walter')
    print(f"cache.get('Walter') = {result}") #empty string


if __name__ == "__main__":
    main()
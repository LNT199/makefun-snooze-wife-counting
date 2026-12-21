ENTRY = "Five more minutes — my wife just whispered 'eight' without opening her eyes; she's counting my snoozes, and I don't know what happens at ten."


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()

import argparse
from pyjokes import pyjokes


def create_argparser():
    parser = argparse.ArgumentParser(
        description="One line jokes for programmers (jokes as a service)"
    )

    parser.add_argument(
        "-c",
        "--category",
        dest="category",
        choices=["neutral", "chuck", "student", "all"],
        default="neutral",
        help="Joke category.",
    )

    parser.add_argument(
        "-l",
        "--language",
        dest="language",
        choices=[
            "en",
            "de",
            "es",
            "fr",
            "gl",
            "eu",
            "it",
            "hu",
            "lt",
            "pl",
            "cs",
            "ru",
            "sv",
            "tr",
        ],
        default="en",
        help="Joke language.",
    )

    parser.add_argument(
        "-d",
        "--daily",
        dest="daily",
        action="store_true",
        help="Show the joke of the day instead of a random joke.",
    )

    return parser


def main():
    parser = create_argparser()

    try:
        args = parser.parse_args()
    except argparse.ArgumentError as exc:
        print("Error parsing arguments.")
        parser.error(str(exc.message))
        exit(-1)

    try:
        get = pyjokes.get_joke_of_the_day if args.daily else pyjokes.get_joke
        joke = get(language=args.language, category=args.category)
    except pyjokes.LanguageNotFoundError:
        print("No such language %s" % args.language)
        exit(-1)
    except pyjokes.CategoryNotFoundError:
        print("No such category %s" % args.category)
        exit(-1)

    print(joke)


if __name__ == "__main__":
    main()

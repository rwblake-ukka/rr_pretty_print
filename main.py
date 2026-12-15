"""Indent .rr files so they're more human-readable"""


import argparse


def main():
    parser = argparse.ArgumentParser(
        prog="rr_pretty.py",
        description="Indent .rr files so they're more human-readable"
        )
    parser.add_argument("infile")
    parser.add_argument("outfile")
    parser.add_argument("-i", "--indentation_spaces", type=int, default=4)
    args = parser.parse_args()
    
    indentation_level = 0

    def indentation():
        return " " * args.indentation_spaces * indentation_level

    with open(args.infile, "r") as infile, open(args.outfile, "w") as outfile:
        for line in infile.readlines():
            if line[0] == '!':
                if line[1:].startswith("END"):
                    indentation_level -= 1
                    outfile.write(indentation() + line)
                else:
                    outfile.write(indentation() + line)
                    indentation_level += 1
            else:
                outfile.write(indentation() + line)


if __name__ == "__main__":
    main()


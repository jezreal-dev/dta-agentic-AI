# from pathlib import Path
import zipfile

to_zip = ['./assignments/week-02/submission.md']


def create_zip(zipf, fn, opt):
    with zipfile.ZipFile(zipf, opt, allowZip64=True) as z:
        for f in fn:
            z.write(f)

create_zip('./week-02.zip', to_zip, 'w')









# # import os, fnmatch


# def glob_match(fld, search):
#     p = Path(fld)
#     for n in p.glob(search):
#         print(n)

# glob_match('./assignments/subfolder', '*.md')



# def list_dir(fld):
#     for fn in os.listdir(fld):
#         print(fn)

# list_dir('./assignments')

# def ends_with(fld, search):
#     for fn in os.listdir(fld):
#         if fn.endswith(search):
#             print(fn)

# def starts_with(fld, search):
#     for fn in os.listdir(fld):
#         if fn.startswith(search):
#             print(fn)


# ends_with('./assignments/week-02', '.md')
# starts_with('./assignments/week-02', 'template')

# def match(fld, search):
#     for fn in os.listdir(fld):
#         if fnmatch.fnmatch(fn, search):
#             print(fn)

# match('./assignments/week-02', '*_.md')

# def match(fld, search):
#     for fn in os.listdir(fld):
#         if fnmatch.fnmatch(fn, search):
#             print(fn)

# match('./assignments/week-02', '*_.md')


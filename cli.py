import sys
import os
import pdfplumber
import argparse

parser = argparse.ArgumentParser(description="Search for text in files")
parser.add_argument("directory", help="Directory to search in")
parser.add_argument("text", help="Text to search for")
parser.add_argument("--name", help="Search for text in file names only", action="store_true")
parser.add_argument("--content", help="Search for text in file content only", action="store_true")
parser.add_argument("--all", help="Search for text in both file names and content", action="store_true")

args = parser.parse_args()


def read_pdf_content(file_path, search_text):
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                content = page.extract_text()
                brokenLines = content.split("\n");
                for i in range(len(brokenLines)):
                    if search_text.lower() in brokenLines[i].lower():
                        print(file_path + ":" + str(i + 1) + " → contains match in PDF content");
                        break;

    except Exception as e:
        print("An error occurred while reading the PDF file: ", e);

def handlePrintingOfFilesPath(directory):
    itemList = [];
    for item in os.listdir(directory):
        if os.path.isdir(os.path.join(directory, item)):
            itemList.extend(handlePrintingOfFilesPath(os.path.join(directory, item)));
        else:
            itemList.append(os.path.join(directory, item));
    return itemList;


def read_file_content(file_path, text_to_search_in_file_content):
    try:
        with open(file_path, 'r') as file:
            content = file.read();
            if text_to_search_in_file_content.lower() in content.lower():
                
                lines = content.split("\n");
                for i in range(len(lines)):
                    if text_to_search_in_file_content.lower() in lines[i].lower():
                        print(file_path + ":" + str(i + 1) + " → contains match");
                        break;

    except Exception as e:
        print("An error occurred while reading the file: ", e);


def find_files_with_text_in_name(fileList, text_to_search):
    matchingFiles = [];
    for file in fileList:
        splitFileName = os.path.basename(file).split("/");
        fileNameWithoutExtension = splitFileName[len(splitFileName) - 1].split(".")[0];
        if text_to_search.lower() in fileNameWithoutExtension.lower():
           matchingFiles.append(file)
    print("found " + str(len(matchingFiles)) + " matching file(s):");
    for file in matchingFiles:
        print("file path: ", file);

def find_files_with_text_in_content(file_list, text_to_search):
    print("searching for the text in the file content...");
    for file in file_list:
        extension = file.split("/")[len(file.split("/")) - 1].split(".")[len(file.split(".")) - 1];
        if extension == "txt":
            read_file_content(file, text_to_search);
        if extension == "pdf":
            read_pdf_content(file, text_to_search);


def search_files():      
    directory = args.directory;
    text_to_search = args.text;
    
    if directory == "" or text_to_search == "":
        print("Please provide both directory and text to search for as command line arguments.");
        return;
     
    #print all the files in the directory
    fileList = handlePrintingOfFilesPath(directory);
    if args.name:
        find_files_with_text_in_name(fileList, text_to_search);
    if args.content:
        find_files_with_text_in_content(fileList, text_to_search);
    elif args.all:
        find_files_with_text_in_name(fileList, text_to_search);
        find_files_with_text_in_content(fileList, text_to_search);


search_files();
 
import pickle
from addressbook import AddressBook


def save_data(book, filename="addressbook.pkl"):
    # save contacts book into pickle file
    with open(filename, "wb") as f:
        pickle.dump(book, f)

def load_data(filename="addressbook.pkl"):
    # load contact book from pickle file if exists, if not - create new AddressBook
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook() 
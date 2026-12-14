class Reader:
    def __init__(self,reader_id,name,reader_type):
        self.reader_id = reader_id
        self.name = name
        self._reader_type = reader_type
        if reader_type =="teacher":
            self._max = 10
        elif reader_type =="student":
            self._max = 5
        else:
            raise TypeError("读者类型只能是“student”或“teacher”。")
        self._borrowed_list = []

    @property
    def reader_id(self):
        return self._reader_id
    @reader_id.setter
    def reader_id(self,value):
        if not str(value).strip():
            raise ValueError("编号不能为空。")
        self._reader_id = value

    @property
    def name(self):
        return self.name
    @name.setter
    def name(self,value):
        if not str(value).strip():
            raise ValueError("姓名不能为空。")

    @property
    def reader_type(self):
        return self._reader_type

    @property
    def max(self):
        return self._max



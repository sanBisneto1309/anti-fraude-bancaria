class HashTable:
    def __init__(self, capacity=64):
        self.capacity = capacity
        self.size     = 0
        self.buckets  = [None] * capacity  # array fixo de buckets

    def _hash(self, key):
        # hash manual: soma dos valores ASCII * posição
        total = 0
        for i, char in enumerate(str(key)):
            total += ord(char) * (i + 1)
        return total % self.capacity

    def insert(self, key, value):
        # redimensiona se fator de carga > 0.7
        if self.size / self.capacity > 0.7:
            self._resize()

        index = self._hash(key)

        # sondagem linear: procura próximo bucket livre
        while self.buckets[index] is not None:
            if self.buckets[index][0] == key:
                valores = self.buckets[index][1]
                if value not in valores:
                    valores.append(value)
                return  # ← mesma indentação do 'valores = ...'
            index = (index + 1) % self.capacity

        # primeira inserção — cria a lista
        self.buckets[index] = (key, [value])
        self.size += 1

    def get(self, key):
        index = self._hash(key)

        while self.buckets[index] is not None:
            if self.buckets[index][0] == key:
                return self.buckets[index][1]  # retorna a lista
        index = (index + 1) % self.capacity
    
        return []  # não encontrado → lista vazia

    def _resize(self):
        # dobra a capacidade e reinsere tudo — O(N)
        old_buckets   = self.buckets
        self.capacity *= 2
        self.buckets  = [None] * self.capacity
        self.size     = 0

        for bucket in old_buckets:
            if bucket is not None:
                self.insert(bucket[0], bucket[1])
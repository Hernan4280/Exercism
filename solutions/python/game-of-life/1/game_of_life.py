def tick(matrix: list[list[int]]) -> list[list[int]]:

    if not matrix or not matrix[0]:
        return []
    
    rows = len(matrix)
    columns = len(matrix[0])
    new_matrix = [[0 for _ in range(columns)] for _ in range(rows)]

    for row in range(rows):
        for column in range(columns):
            living_neighbor = count_live_neighbors(row, column, rows, columns, matrix)
            cell = matrix[row][column]
            if living_neighbor == 3 or (cell == 1 and living_neighbor == 2):
                new_matrix[row][column] = 1
    return new_matrix


def count_live_neighbors(row: int, column: int, rows: int, columns: int, matrix: list[list[int]]) -> int:

    neighbors_position = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]
    count = 0
    
    for dr, dc in neighbors_position:
        new_row = row + dr
        new_column = column + dc
        
        if 0 <= new_row < rows and 0 <= new_column < columns:
            neighbor = matrix[new_row][new_column]
            
            if neighbor == 1:
                count += 1
    return count

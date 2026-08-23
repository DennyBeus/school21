import re
import sys
from datetime import *
from collections import Counter

class Ratings:
    """
    Analyzing data from ratings.csv
    """
    def __init__(self, path_to_the_file, path_to_movies=None):
        """
        Put here any fields that you think you will need.
        """
        try:
            with open(path_to_the_file, 'r', encoding='utf-8') as file:
                titles = file.readline().strip('\n').split(',')
                lst = []
                for i in range(1000):
                    dct = {}
                    line = file.readline().strip('\n').split(',')
                    if len(line) != len(titles):
                        continue
                    for j in range(len(titles)):
                        dct[titles[j]] = line[j]
                    lst.append(dct)
        except (FileNotFoundError, IOError):
            lst = []

        self.data = lst

        self.id_to_name = {}
        if path_to_movies:
            try:
                with open(path_to_movies, 'r', encoding='utf-8') as file:
                    file.readline()
                    for line in file:
                        parts = re.findall(r'"[^"]*"|[^,]+', line)
                        if len(parts) >= 2:
                            self.id_to_name[parts[0]] = parts[1].strip('"')
            except (FileNotFoundError, IOError):
                pass

        self.movies_data = []
        for row in lst:
            enriched = dict(row)
            enriched['title'] = self.id_to_name.get(row['movieId'], row['movieId'])
            self.movies_data.append(enriched)

        self.movies = Ratings.Movies(lst, self.id_to_name)
        self.users = Ratings.Users(lst, self.id_to_name)

    class Movies:
        def __init__(self, data, id_to_name=None):
            self.data = data
            self.id_to_name = id_to_name or {}

        def dist_by_year(self):
            """
            The method returns a dict where the keys are years and the values are counts. 
            Sort it by years ascendingly. You need to extract years from timestamps.
            """
            lst_years = []
            for i in range(len(self.data)):
                sec = int(self.data[i]['timestamp'])
                year = datetime.fromtimestamp(sec).year
                lst_years.append(year)
                
            ratings_by_year = dict(sorted(dict(Counter(lst_years)).items(), key=lambda x: x[0]))

            return ratings_by_year
        
        def dist_by_rating(self):
            """
            The method returns a dict where the keys are ratings and the values are counts.
            Sort it by ratings ascendingly.
            """
            lst_ratings = [float(line['rating']) for line in self.data]

            ratings_distribution = dict(sorted(dict(Counter(lst_ratings)).items(), key=lambda x: x[0]))
            
            return ratings_distribution
        
        def top_by_num_of_ratings(self, n):
            """
            The method returns top-n movies by the number of ratings. 
            It is a dict where the keys are movie titles and the values are numbers.
            Sort it by numbers descendingly.
            """
            lst_top = []
            for i in range(len(self.data)):
                lst_top.append(self.data[i]['movieId'])

            id_to_count = dict(sorted(dict(Counter(lst_top)).items(), key=lambda x: x[1], reverse=True)[:n])

            top_movies = {}
            for i, j in id_to_count.items():
                name = self.id_to_name[i]
                top_movies[name] = j

            return top_movies
        
        def top_by_ratings(self, n, metric='average'):
            """
            The method returns top-n movies by the average or median of the ratings.
            It is a dict where the keys are movie titles and the values are metric values.
            Sort it by metric descendingly.
            The values should be rounded to 2 decimals.
            """
            dct_ratings = {}
            for i in range(len(self.data)):
                if dct_ratings.get(self.data[i]['movieId']) == None:
                    dct_ratings[self.data[i]['movieId']] = [self.data[i]['rating']]
                else:
                    dct_ratings[self.data[i]['movieId']].append(self.data[i]['rating'])

            if metric == 'average':
                for movie_id, lst_values in dct_ratings.items():
                    sum = 0
                    for j in range(len(lst_values)):
                        sum += float(lst_values[j])
                    average = round(sum / len(lst_values), 2)
                    dct_ratings[movie_id] = average

                id_to_values = dict(sorted(dct_ratings.items(), key=lambda x: x[1], reverse=True)[:n])
            
            if metric == 'median':
                for movie_id, lst_values in dct_ratings.items():
                    sorted_values = sorted(lst_values)
                    if len(sorted_values) % 2 == 0:
                        left_elem = float(sorted_values[len(sorted_values) // 2 - 1])
                        right_elem = float(sorted_values[len(sorted_values) // 2])
                        median = round((left_elem + right_elem) / 2, 2)
                        dct_ratings[movie_id] = median
                    else:
                        middle_elem = float(sorted_values[len(sorted_values) // 2])
                        median = round((middle_elem), 2)
                        dct_ratings[movie_id] = median

                id_to_values = dict(sorted(dct_ratings.items(), key=lambda x: x[1], reverse=True)[:n])

            top_movies = {}
            for i, j in id_to_values.items():
                name = self.id_to_name[i]
                top_movies[name] = j

            return top_movies
        
        def top_controversial(self, n):
            """
            The method returns top-n movies by the variance of the ratings.
            It is a dict where the keys are movie titles and the values are the variances.
            Sort it by variance descendingly.
            The values should be rounded to 2 decimals.
            """
            dct_ratings = {}
            for i in range(len(self.data)):
                if dct_ratings.get(self.data[i]['movieId']) == None:
                    dct_ratings[self.data[i]['movieId']] = [self.data[i]['rating']]
                else:
                    dct_ratings[self.data[i]['movieId']].append(self.data[i]['rating'])

            for movie_id, lst_values in dct_ratings.items():
                sum = 0
                for i in range(len(lst_values)):
                    sum += float(lst_values[i])
                average = sum / len(lst_values)
                total = 0
                for j in range(len(lst_values)):
                    total += (float(lst_values[j]) - average) ** 2
                variance = round(total / len(lst_values), 2)
                dct_ratings[movie_id] = variance

            sorted_variance = dict(sorted(dct_ratings.items(), key=lambda x: x[1], reverse=True)[:n])

            top_movies = {}
            for i, j in sorted_variance.items():
                name = self.id_to_name[i]
                top_movies[name] = j

            return top_movies

    class Users(Movies):
        """
        In this class, three methods should work.
        The 1st returns the distribution of users by the number of ratings made by them.
        The 2nd returns the distribution of users by average or median ratings made by them.
        The 3rd returns top-n users with the biggest variance of their ratings.
        Inherit from the class Movies. Several methods are similar to the methods from it.
        """
        def dist_by_num_of_ratings(self):

            user_counts = Counter(row['userId'] for row in self.data)
            dist = dict(sorted(dict(Counter(user_counts.values())).items(), key=lambda x: x[0]))

            return dist

        def dist_by_ratings(self, metric='average'):

            dct_ratings = {}
            for i in range(len(self.data)):
                if dct_ratings.get(self.data[i]['userId']) == None:
                    dct_ratings[self.data[i]['userId']] = [self.data[i]['rating']]
                else:
                    dct_ratings[self.data[i]['userId']].append(self.data[i]['rating'])

            if metric == 'average':
                for movie_id, lst_values in dct_ratings.items():
                    sum = 0
                    for j in range(len(lst_values)):
                        sum += float(lst_values[j])
                    average = round(sum / len(lst_values), 2)
                    dct_ratings[movie_id] = average

                id_to_values = dict(sorted(dct_ratings.items(), key=lambda x: x[1], reverse=True))
            
            if metric == 'median':
                for movie_id, lst_values in dct_ratings.items():
                    sorted_values = sorted(lst_values)
                    if len(sorted_values) % 2 == 0:
                        left_elem = float(sorted_values[len(sorted_values) // 2 - 1])
                        right_elem = float(sorted_values[len(sorted_values) // 2])
                        median = round((left_elem + right_elem) / 2, 2)
                        dct_ratings[movie_id] = median
                    else:
                        middle_elem = float(sorted_values[len(sorted_values) // 2])
                        median = round((middle_elem), 2)
                        dct_ratings[movie_id] = median

                id_to_values = dict(sorted(dct_ratings.items(), key=lambda x: x[1], reverse=True))

            dist = dict(sorted(dict(Counter(id_to_values.values())).items(), key=lambda x: x[0]))

            return dist

        def top_controversial(self, n):
            
            dct_ratings = {}
            for i in range(len(self.data)):
                if dct_ratings.get(self.data[i]['userId']) == None:
                    dct_ratings[self.data[i]['userId']] = [self.data[i]['rating']]
                else:
                    dct_ratings[self.data[i]['userId']].append(self.data[i]['rating'])

            for movie_id, lst_values in dct_ratings.items():
                sum = 0
                for i in range(len(lst_values)):
                    sum += float(lst_values[i])
                average = sum / len(lst_values)
                total = 0
                for j in range(len(lst_values)):
                    total += (float(lst_values[j]) - average) ** 2
                variance = round(total / len(lst_values), 2)
                dct_ratings[movie_id] = variance

            sorted_variance = dict(sorted(dct_ratings.items(), key=lambda x: x[1], reverse=True)[:n])

            return sorted_variance

if __name__ == '__main__':
    path = sys.argv[1]
    movies_path = sys.argv[2]
    n = int(sys.argv[3])
    command = sys.argv[4]
    r = Ratings(path, movies_path)
    print('---r.movies.dist_by_rating()---')
    print(r.movies.dist_by_rating())
    print()
    print('---r.movies.dist_by_year()---')
    print(r.movies.dist_by_year())
    print()
    print('---r.movies.top_by_num_of_ratings(n)---')
    print(r.movies.top_by_num_of_ratings(n))
    print()
    print('---r.movies.top_by_ratings(n, metric=command)---')
    print(r.movies.top_by_ratings(n, metric=command))
    print()
    print('---r.movies.top_controversial(n)---')
    print(r.movies.top_controversial(n))
    print()
    print('---r.users.dist_by_num_of_ratings()---')
    print(r.users.dist_by_num_of_ratings())
    print()
    print('---r.users.dist_by_ratings(metric=command)---')
    print(r.users.dist_by_ratings(metric=command))
    print()
    print('---r.users.top_controversial(n)---')
    print(r.users.top_controversial(n))

# python3 ratings.py ../data-samples/ratings.csv ../data-samples/movies.csv 10 average

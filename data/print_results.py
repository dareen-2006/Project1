#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/print_results.py
#                                                                             
# PROGRAMMER: Dareen Abu Aisheh
# DATE CREATED:4/9
# REVISED DATE: 
# PURPOSE: Create a function print_results that prints the results statistics
#          from the results statistics dictionary (results_stats_dic). It 
#          should also allow the user to be able to print out cases of misclassified
#          dogs and cases of misclassified breeds of dog using the Results 
#          dictionary (results_dic).  
#         This function inputs:
#            -The results dictionary as results_dic within print_results 
#             function and results for the function call within main.
#            -The results statistics dictionary as results_stats_dic within 
#             print_results function and results_stats for the function call within main.
#            -The CNN model architecture as model wihtin print_results function
#             and in_arg.arch for the function call within main. 
#            -Prints Incorrectly Classified Dogs as print_incorrect_dogs within
#             print_results function and set as either boolean value True or 
#             False in the function call within main (defaults to False)
#            -Prints Incorrectly Classified Breeds as print_incorrect_breed within
#             print_results function and set as either boolean value True or 
#             False in the function call within main (defaults to False)
#         This function does not output anything other than printing a summary
#         of the final results.
##
# TODO 6: Define print_results function below, specifically replace the None
#       below by the function definition of the print_results function. 
#       Notice that this function doesn't to return anything because it  
#       prints a summary of the results using results_dic and results_stats_dic
# 
def print_results(results_dic, results_stats_dic, model, print_incorrect_dogs = False, print_incorrect_breed = False):
    print("\n*** Summary of results using {} model ***\n".format(model))  
    print("Number of Images : ",results_stats_dic['n_images'])
    print("Number of Dog Images",results_stats_dic['n_dogs_img'])
    print("Number of Not-a Dog Images",results_stats_dic['n_notdogs_img'])
    for key in results_stats_dic :
        if key[0]=='p':
            print(key," : ",results_stats_dic[key],"%")

    if print_incorrect_dogs == True and results_stats_dic['n_correct_dogs'] + results_stats_dic['n_correct_notdogs'] != results_stats_dic['n_images']:
        print("\nMisclassified Dogs : \n")
        for key in results_dic:
            if sum(results_dic[key][3:]) == 1:
                print("pet image : ",results_dic[key][0] ," , classifier label : ",results_dic[key][1],"\n")
          
                
    if print_incorrect_breed == True and results_stats_dic['n_correct_dogs'] != results_stats_dic['n_correct_breed']:
        print("\nMisclassified Breed : \n")
        for key in results_dic:
            if sum(results_dic[key][3:]) == 2 and results_dic[key][2] == 0:
                print("pet image : ",results_dic[key][0] ," , classifier label : ",results_dic[key][1],"\n")

                

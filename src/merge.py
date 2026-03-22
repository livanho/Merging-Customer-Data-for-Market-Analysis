def merge(customerData1, m, customerData2, n):
  i = m - 1  # Pointer for end of valid elements in customerData1
  j = n - 1  # Pointer for customerData2
  k = m + n - 1  # Pointer for placement in customerData1

  while j >= 0:
      if i >= 0 and customerData1[i] > customerData2[j]:
          customerData1[k] = customerData1[i]
          i -= 1
      else:
          customerData1[k] = customerData2[j]
          j -= 1
      k -= 1


def main():
    # Simple demonstration when running this module directly
    arr1 = [101, 104, 107, 0, 0, 0]
    arr2 = [102, 105, 108]
    merge(arr1, 3, arr2, 3)
    print("Merged array:", arr1)


if __name__ == "__main__":
    main()
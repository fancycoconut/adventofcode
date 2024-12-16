// See https://aka.ms/new-console-template for more information
Console.WriteLine("Hello, World!");

void Part1(string filename)
{
  var lines = File.ReadAllLines(filename);
  var mapReader = new CharMapReader(lines);
  var map = mapReader.GetMap();
}


public class CharMapReader
{
  private int _width;
  private int _height;

  private readonly char[,] _map;

  public CharMapReader(string[] lines)
  {
    _height = lines.Length;
    _width = lines[0].Length;
    _map = BuildMap(lines);
  }

  public char[,] GetMap() => _map;

  private char[,] BuildMap(string[] lines)
  {
    var map = new char[_width, _height];

    var x = 0;
    var y = 0;
    foreach (var line in lines)
    {
      foreach (var letter in line)
      {
        map[x, y] = letter;
        x++;
      }

      y++;
      x = 0;
    }

    return map;
  }
}